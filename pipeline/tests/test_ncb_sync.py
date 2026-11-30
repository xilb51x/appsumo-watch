"""Offline unit tests for pipeline/ncb_sync.py. No network. Run: python3 -m unittest discover -s pipeline/tests"""
import copy, json, os, re, shutil, subprocess, sys, tempfile, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, 'pipeline'))
import ncb_sync as S  # noqa: E402

FIX = os.path.join(HERE, 'fixtures', 'data')
SCHEMA_MD = os.path.join(ROOT, 'pipeline', 'schema', 'ncb-schema.md')
RUN2 = '46500000001'


def counts(ops, op='create'):
    return {t: sum(1 for o in ops if o['table'] == t and o['op'] == op) for t in S.TABLES}


def snapshot(data_dir=FIX, run_id=None):
    return S.load_snapshot(data_dir, run_id)


def first_state():
    return S.apply_plan({}, S.plan_sync({}, snapshot()))


class Fixture:
    """A writable copy of the fixture data dir that can play a second run."""

    def __init__(self):
        self.dir = tempfile.mkdtemp(prefix='ncbfix-')
        shutil.copytree(FIX, self.dir, dirs_exist_ok=True)

    def path(self, *p):
        return os.path.join(self.dir, *p)

    def edit_json(self, rel, fn):
        with open(self.path(rel)) as f:
            d = json.load(f)
        fn(d)
        with open(self.path(rel), 'w') as f:
            json.dump(d, f)

    def next_run(self, run_id=RUN2):
        def bump(m):
            m['run_id'] = run_id
            m['started_et'] = '2026-12-01T06:30:05-05:00'
            m['ended_et'] = '2026-12-01T06:30:40-05:00'
        self.edit_json('shadow/latest-manifest.json', bump)

    def edit_v7(self, slug, **changes):
        import csv
        p = self.path('appsumo', 'reports', 'v7-master-scores.csv')
        with open(p, newline='') as f:
            rows = list(csv.DictReader(f))
        for r in rows:
            if r['slug'] == slug:
                r.update({k: str(v) for k, v in changes.items()})
        with open(p, 'w', newline='') as f:
            w = csv.DictWriter(f, fieldnames=S.V7_COLUMNS, lineterminator='\n')
            w.writeheader()
            w.writerows(rows)

    def close(self):
        shutil.rmtree(self.dir, ignore_errors=True)


class FirstSync(unittest.TestCase):
    def test_creates_one_row_per_entity(self):
        c = counts(S.plan_sync({}, snapshot()))
        self.assertEqual(c['deals'], 6)
        self.assertEqual(c['deal_details'], 6)
        self.assertEqual(c['scores'], 6)
        self.assertEqual(c['price_history'], 6)
        self.assertEqual(c['owned_tools'], 2)
        self.assertEqual(c['runs'], 1)

    def test_scores_match_v7_csv(self):
        st = first_state()
        latest = {r['slug']: r for r in st['scores'] if r['is_latest']}
        import csv
        with open(os.path.join(FIX, 'appsumo', 'reports', 'v7-master-scores.csv'), newline='') as f:
            src = {r['slug']: r for r in csv.DictReader(f)}
        self.assertEqual(set(latest), set(src))
        for slug, r in src.items():
            self.assertEqual(latest[slug]['v7_verdict'], r['v7_verdict'])
            self.assertEqual(latest[slug]['v7_score'], float(r['v7_score']))
            self.assertEqual(latest[slug]['model'], 'v7')

    def test_new_deal_event_per_deal(self):
        st = first_state()
        self.assertEqual(sorted(e['slug'] for e in st['events'] if e['kind'] == 'new_deal'),
                         sorted(r['slug'] for r in st['deals']))

    def test_rows_fit_schema(self):
        st = first_state()
        for t in S.TABLES:
            for r in st[t]:
                self.assertEqual(set(r) - {'id'}, set(S.SCHEMA[t]['columns']), t)

    def test_times_are_utc_or_dates(self):
        st = first_state()
        iso = re.compile(r'^\d{4}-\d{2}-\d{2}(T\d{2}:\d{2}:\d{2}Z)?$')
        for t in S.TABLES:
            for c, kind in S.SCHEMA[t]['columns'].items():
                if kind == S.D:
                    for r in st[t]:
                        if r[c] is not None:
                            self.assertRegex(r[c], iso, f'{t}.{c}')

    def test_run_row(self):
        run = first_state()['runs'][0]
        self.assertEqual(run['run_id'], '46492185822')
        self.assertEqual(run['workflow'], 'appsumo-prefilter-shadow.yml')
        self.assertTrue(run['ok'])
        self.assertEqual(run['new_count'], 6)


class Idempotent(unittest.TestCase):
    """Spec acceptance test 2."""

    def test_second_sync_same_snapshot_is_empty(self):
        st = first_state()
        self.assertEqual(S.plan_sync(st, snapshot()), [])

    def test_second_sync_new_run_unchanged_data_adds_no_rows(self):
        fx = Fixture()
        try:
            st = first_state()
            fx.next_run()
            ops = S.plan_sync(st, snapshot(fx.dir))
            c = counts(ops)
            self.assertEqual(c['deals'], 0)
            self.assertEqual(c['price_history'], 0)
            self.assertEqual(c['events'], 0)
            self.assertEqual(c['scores'], 0)
            self.assertEqual(c['runs'], 1)  # the new run itself is recorded
            st2 = S.apply_plan(st, ops)
            self.assertEqual(S.plan_sync(st2, snapshot(fx.dir)), [])
        finally:
            fx.close()

    def test_cli_twice_with_state(self):
        tmp = tempfile.mkdtemp()
        try:
            state = os.path.join(tmp, 'state.json')
            cmd = [sys.executable, os.path.join(ROOT, 'pipeline', 'ncb_sync.py'), '--data-dir', FIX, '--dry-run']
            out1 = json.loads(subprocess.run(cmd + ['--write-state', state], check=True, capture_output=True,
                                             text=True).stdout)
            out2 = json.loads(subprocess.run(cmd + ['--state', state], check=True, capture_output=True,
                                             text=True).stdout)
            self.assertGreater(out1['ops'], 0)
            self.assertEqual(out2['ops'], 0)
        finally:
            shutil.rmtree(tmp)

    def test_cli_refuses_writes(self):
        r = subprocess.run([sys.executable, os.path.join(ROOT, 'pipeline', 'ncb_sync.py'), '--data-dir', FIX],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 2)


class ChangeFeed(unittest.TestCase):
    """Spec acceptance test 3 and the other event kinds."""

    def setUp(self):
        self.fx = Fixture()
        self.st = first_state()
        self.fx.next_run()

    def tearDown(self):
        self.fx.close()

    def plan(self):
        return S.plan_sync(self.st, snapshot(self.fx.dir))

    def events(self, ops):
        return [o['fields'] for o in ops if o['table'] == 'events' and o['op'] == 'create']

    def test_one_plus_price_change(self):
        self.fx.edit_json('appsumo/deal-db/seen.json', lambda d: d['deals']['brainer'].update(plus_price=47.2))
        ops = self.plan()
        self.assertEqual(counts(ops)['price_history'], 1)
        ev = self.events(ops)
        self.assertEqual([(e['slug'], e['kind'], e['field'], e['old_value'], e['new_value']) for e in ev],
                         [('brainer', 'price_change', 'plus_price', '53.1', '47.2')])
        self.assertEqual(S.plan_sync(S.apply_plan(self.st, ops), snapshot(self.fx.dir)), [])

    def test_verdict_change_adds_score_row_and_flips_latest(self):
        self.fx.edit_v7('apix-drive', v7_verdict='Skip', v7_score='49.5', v7_grade='Skip')
        ops = self.plan()
        self.assertEqual(counts(ops)['scores'], 1)
        flips = [o for o in ops if o['table'] == 'scores' and o['op'] == 'update']
        self.assertEqual([o['fields'] for o in flips], [{'is_latest': False}])
        self.assertEqual([(e['kind'], e['old_value'], e['new_value']) for e in self.events(ops)],
                         [('verdict_change', 'Watch', 'Skip')])
        st2 = S.apply_plan(self.st, ops)
        self.assertEqual(sum(1 for r in st2['scores'] if r['slug'] == 'apix-drive' and r['is_latest']), 1)

    def test_score_only_change(self):
        self.fx.edit_v7('brainer', v7_score='80.9')
        kinds = [e['kind'] for e in self.events(self.plan())]
        self.assertEqual(kinds, ['score_change'])

    def test_rank_move_updates_in_place(self):
        self.fx.edit_v7('brainer', rank_v7='2', rank_move='24')
        ops = self.plan()
        self.assertEqual(counts(ops)['scores'], 0)
        self.assertEqual([o['fields'] for o in ops if o['table'] == 'scores'], [{'rank_v7': 2, 'rank_move': 24}])

    def test_gone_then_back(self):
        self.fx.edit_json('appsumo/deal-db/seen.json', lambda d: d['deals']['opengraph'].update(status='gone'))
        ops = self.plan()
        self.assertEqual([(e['slug'], e['kind']) for e in self.events(ops)], [('opengraph', 'ended')])
        st2 = S.apply_plan(self.st, ops)
        self.fx.edit_json('appsumo/deal-db/seen.json', lambda d: d['deals']['opengraph'].update(status='current'))
        self.fx.next_run('46500000002')
        ops = S.plan_sync(st2, snapshot(self.fx.dir))
        self.assertEqual([(e['slug'], e['kind']) for e in self.events(ops)], [('opengraph', 'reappeared')])

    def test_deadline_set(self):
        self.fx.edit_json('appsumo/deal-db/seen.json',
                          lambda d: d['deals']['brainer'].update(end_date='2026-12-24T23:59:59-05:00'))
        ev = self.events(self.plan())
        self.assertEqual([(e['kind'], e['new_value']) for e in ev], [('deadline_set', '2026-12-25T04:59:59Z')])


class OwnedTools(unittest.TestCase):
    def test_restricted_columns_never_imported(self):
        rows = S.build_owned(os.path.join(FIX, 'appsumo', 'capabilities.csv'))
        blob = json.dumps(rows)
        self.assertNotIn('SENTINEL', blob)
        self.assertIsNone(re.search(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}', blob))
        self.assertNotIn('proxied-alias', blob)
        for r in rows:
            self.assertFalse(set(r) & S.OWNED_NEVER)

    def test_codes_counted_slug_derived_dates_null(self):
        rows = {r['name']: r for r in S.build_owned(os.path.join(FIX, 'appsumo', 'capabilities.csv'))}
        a = rows['Synthetic Tool A']
        self.assertEqual(a['codes_count'], 2)
        self.assertEqual(a['slug'], 'opengraph')
        self.assertIsNone(a['purchase_date'])
        self.assertIsNone(a['refund_by'])

    def test_human_filled_dates_survive_resync(self):
        st = first_state()
        for r in st['owned_tools']:
            r['refund_by'] = '2026-12-28'
        self.assertEqual(S.plan_sync(st, snapshot()), [])


class Guards(unittest.TestCase):
    def test_bad_slugs_ignored(self):
        snap = copy.deepcopy(snapshot())
        snap['seen']['../etc'] = {'name': 'x', 'status': 'current'}
        snap['v7'].append(dict(snap['v7'][0], slug='Bad Slug'))
        slugs = {o['fields']['slug'] for o in S.plan_sync({}, snap) if o['table'] == 'deals'}
        self.assertNotIn('../etc', slugs)
        self.assertNotIn('Bad Slug', slugs)

    def test_no_timezone_guessing(self):
        self.assertIsNone(S.to_utc('2026-11-30T10:00:00'))
        self.assertEqual(S.to_utc('2026-10-25T10:36:20-0400'), '2026-10-25T14:36:20Z')
        self.assertEqual(S.to_utc('2026-11-30'), '2026-11-30')

    def test_unknown_column_rejected(self):
        with self.assertRaises(ValueError):
            S.typed('deals', {'slug': 'x', 'codes': 'nope'})


class SchemaDoc(unittest.TestCase):
    """pipeline/schema/ncb-schema.md must list exactly the columns and types in SCHEMA."""

    def test_doc_matches_code(self):
        with open(SCHEMA_MD) as f:
            md = f.read()
        doc, table = {}, None
        for line in md.splitlines():
            m = re.match(r'^### `(\w+)`', line)
            if m:
                table = m.group(1)
                doc[table] = {}
                continue
            m = re.match(r'^\| `(\w+)` \| (\w+) \|', line)
            if m and table:
                doc[table][m.group(1)] = m.group(2)
        self.assertEqual(set(doc), set(S.SCHEMA))
        for t, spec in S.SCHEMA.items():
            self.assertEqual(doc[t], spec['columns'], t)


if __name__ == '__main__':
    unittest.main()
