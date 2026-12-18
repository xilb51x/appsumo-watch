"""Offline unit tests for pipeline/ncb_sync.py. No network. Run: python3 -m unittest discover -s pipeline/tests"""
import copy, io, json, os, re, shutil, subprocess, sys, tempfile, unittest, urllib.parse
from contextlib import redirect_stderr, redirect_stdout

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


class V7ScoresOn(unittest.TestCase):
    """Base for tests of the old v7 `scores` history writer (off by default since Dec 17 2026)."""

    def setUp(self):
        self._v7 = S.WRITE_V7_SCORES
        S.WRITE_V7_SCORES = True
        super().setUp()

    def tearDown(self):
        S.WRITE_V7_SCORES = self._v7
        super().tearDown()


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


class FirstSync(V7ScoresOn):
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
        self.assertEqual(run['run_trigger'], 'schedule')
        self.assertNotIn('trigger', run)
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
        env = os.environ.copy()
        env.pop('APPSUMO_NCB_WRITE', None)
        r = subprocess.run([sys.executable, os.path.join(ROOT, 'pipeline', 'ncb_sync.py'), '--data-dir', FIX],
                           capture_output=True, text=True, env=env)
        self.assertEqual(r.returncode, 2)
        self.assertNotIn('NCB_SECRET_KEY=', r.stderr)


class ChangeFeed(V7ScoresOn):
    """Spec acceptance test 3 and the other event kinds."""

    def setUp(self):
        super().setUp()
        self.fx = Fixture()
        self.st = first_state()
        self.fx.next_run()

    def tearDown(self):
        self.fx.close()
        super().tearDown()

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

    def test_codes_summary_parsed(self):
        cases = {
            '1 total; 1 activated': (1, '1 activated'),
            '2 total; 1 redeemed, 1 expired': (2, '1 redeemed, 1 expired'),
            '4 stacked': (4, None),
            '1': (1, None),
            'unverified': (None, None),
            '': (None, None),
            'activated (count unverified)': (None, 'activated'),
            'SENTINEL-CODE-1; SENTINEL-CODE-2': (2, None),
        }
        for text, want in cases.items():
            self.assertEqual(S.parse_codes(text), want, text)

    def test_license_status_never_holds_code_text(self):
        rows = S.build_owned(os.path.join(FIX, 'appsumo', 'capabilities.csv'))
        for r in rows:
            self.assertNotIn('SENTINEL', r.get('license_status') or '')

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

    def test_column_counts_match_created_tables(self):
        counts = {t: len(spec['columns']) for t, spec in S.SCHEMA.items()}
        self.assertEqual(counts, {'deals': 27, 'deal_details': 12, 'scores': 42, 'price_history': 6,
                                  'events': 8, 'owned_tools': 18, 'runs': 10, 'scores_v8': 43})
        self.assertEqual(S.SCHEMA['runs']['columns']['run_trigger'], S.T)


class Tagline(unittest.TestCase):
    """deals.tagline is AppSumo's own one-line card description, listing first."""

    def test_listing_card_description_wins(self):
        row = S.build_deal('intray', {'name': 'Intray', 'card_description': '  Unified email client\n for Windows '},
                           {'card_description': 'page text'}, None, None)
        self.assertEqual(row['tagline'], 'Unified email client for Windows')

    def test_falls_back_to_product_page_then_null(self):
        self.assertEqual(S.build_deal('x', {}, {'card_description': 'From the page'}, None, None)['tagline'],
                         'From the page')
        self.assertIsNone(S.build_deal('x', {'card_description': '   '}, {}, None, None)['tagline'])
        self.assertIsNone(S.build_deal('x', None, None, None, None)['tagline'])

    def test_clipped_and_scrubbed(self):
        row = S.build_deal('x', {'card_description': 'mail sales@vendor.example ' + 'y' * 400}, {}, None, None)
        self.assertLessEqual(len(row['tagline']), S.TAGLINE_MAX)
        self.assertNotIn('@', row['tagline'])


class Overview(unittest.TestCase):
    """deals.overview is the opening of the product overview, for the card's second line."""

    def test_overview_text_then_story_then_null(self):
        self.assertEqual(S.build_deal('x', {}, {'overview_text': '  Does A.\n Does B. TL;DR stuff'}, None, None)['overview'],
                         'Does A. Does B.')
        self.assertEqual(S.build_deal('x', {}, {'story_text': 'From the story'}, None, None)['overview'], 'From the story')
        self.assertIsNone(S.build_deal('x', {}, {'overview_text': '   '}, None, None)['overview'])
        self.assertIsNone(S.build_deal('x', None, None, None, None)['overview'])

    def test_clipped_and_scrubbed(self):
        row = S.build_deal('x', {}, {'overview_text': 'mail sales@vendor.example ' + 'y' * 900}, None, None)
        self.assertLessEqual(len(row['overview']), S.OVERVIEW_MAX)
        self.assertNotIn('@', row['overview'])


class Scrub(unittest.TestCase):
    """Emails and proxied aliases are stripped from deal_details free text, not only owned_tools."""

    def test_scrub_replaces_email_and_alias(self):
        self.assertIsNone(S.scrub(None))
        self.assertEqual(S.scrub('ping buyer@secret.example and <proxied-alias-redacted> today'),
                         'ping [redacted] and [redacted] today')

    def test_deal_details_text_is_scrubbed(self):
        detail = {
            'top_reviews': [{'title': 'mail me buyer@secret.example', 'created': '2026-01-01', 'rating': 5,
                             'text': 'also <proxied-alias-redacted> and ops@vendor-b.example'}],
            'reviews_summary': 'Summary for <proxied-alias-redacted>',
            'qa_red_flags': ['asked by user.name+tag@domain.co'],
            'faqs': [{'q': 'hidden@secret.example', 'a': 'not stored'}],
        }
        v6 = {'why': 'owner@box.example said', 'missing_piece': 'plain',
              'argue_against': '<proxied-alias-redacted>', 'refund_or_cancel': 'email ops@vendor-b.example',
              'first_scored': '2026-01-01', 'last_scored': '2026-01-02'}
        row = S.build_details('opengraph', detail, v6)
        blob = json.dumps(row)
        self.assertIsNone(re.search(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}', blob))
        self.assertNotIn('proxied-alias', blob)
        self.assertNotIn('hidden@secret.example', blob)  # FAQ text is not a column; count only
        self.assertEqual(row['faq_count'], 1)
        for col in ('top_reviews_json', 'reviews_summary', 'qa_red_flags_json', 'v6_why', 'v6_argue_against',
                    'v6_refund_or_cancel'):
            self.assertIn('[redacted]', row[col])
        self.assertEqual(row['v6_missing_piece'], 'plain')
        self.assertEqual(row['v6_first_scored'], '2026-01-01')

    def test_plan_redacts_review_email(self):
        fx = Fixture()
        try:
            fx.edit_json('appsumo/deal-db/raw/opengraph.json',
                         lambda d: d['top_reviews'][0].update(text='ping buyer@secret.example please'))
            ops = S.plan_sync({}, snapshot(fx.dir))
            details = [o for o in ops if o['table'] == 'deal_details' and o['fields']['slug'] == 'opengraph']
            blob = json.dumps(details)
            self.assertNotIn('buyer@secret.example', blob)
            self.assertIn('[redacted]', blob)
            self.assertIsNone(re.search(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}', blob))
        finally:
            fx.close()


_SECRET = 'unit-test-secret-value'
_INSTANCE = 'unit_instance'


class _FakeNcb:
    def __init__(self):
        self.rows = {t: [] for t in S.TABLES}
        self.next_id = {t: 1 for t in S.TABLES}
        self.calls = []

    def transport(self, method, url, headers, data):
        self.calls.append((method, url, headers, data))
        parts = urllib.parse.urlsplit(url)
        if parts.hostname != 'api.nocodebackend.com' or parts.scheme != 'https':
            return 400, b'{"message":"bad host"}'
        q = urllib.parse.parse_qs(parts.query)
        if q.get('Instance') != [_INSTANCE] or _SECRET in url:
            return 400, b'{"message":"bad instance"}'
        if headers.get('Authorization') != 'Bearer ' + _SECRET:
            return 401, b'{"message":"unauthorized"}'
        body = json.loads(data.decode()) if data else None
        m = re.fullmatch(r'/read/([a-z0-9_]+)', parts.path)
        if method == 'GET' and m:
            table = m.group(1)
            if '_limit' in q or '_offset' in q or '_sort' in q:
                return 400, b'{"message":"legacy pagination"}'
            limit = int(q['limit'][0])
            page = int(q['page'][0])
            start = (page - 1) * limit
            chunk = self.rows[table][start:start + limit]
            has_more = start + limit < len(self.rows[table])
            return 200, json.dumps({'data': chunk, 'metadata': {'hasMore': has_more}}).encode()
        m = re.fullmatch(r'/create/([a-z0-9_]+)', parts.path)
        if method == 'POST' and m:
            table = m.group(1)
            if table == 'runs':
                if 'trigger' in body or 'run_trigger' not in body:
                    return 422, b'{"message":"runs column"}'
            row = dict(body, id=self.next_id[table])
            self.next_id[table] += 1
            self.rows[table].append(row)
            return 200, json.dumps(row).encode()
        m = re.fullmatch(r'/update/([a-z0-9_]+)/([0-9]+)', parts.path)
        if method == 'PUT' and m:
            table, ident = m.group(1), int(m.group(2))
            for row in self.rows[table]:
                if row['id'] == ident:
                    row.update(body)
                    return 200, json.dumps(row).encode()
            return 404, b'{"message":"missing"}'
        return 405, b'{"message":"nope"}'


class Writer(V7ScoresOn):
    """The NCB client stays offline unless writes are exactly enabled, and upserts on natural keys."""

    def setUp(self):
        super().setUp()
        self._old = {k: os.environ.get(k) for k in ('APPSUMO_NCB_WRITE', 'NCB_INSTANCE', 'NCB_SECRET_KEY', 'EGRESS_LOG')}
        for k in self._old:
            os.environ.pop(k, None)
        self._limit = S.READ_LIMIT
        self._pages = S.MAX_PAGES
        self._urllib = S.NcbClient._urllib

    def tearDown(self):
        S.READ_LIMIT = self._limit
        S.MAX_PAGES = self._pages
        S.NcbClient._urllib = self._urllib
        for k, v in self._old.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v
        super().tearDown()

    def test_refuses_unless_flag_is_exactly_true(self):
        for value in (None, '', 'false', 'True', ' true', 'true '):
            if value is None:
                os.environ.pop('APPSUMO_NCB_WRITE', None)
            else:
                os.environ['APPSUMO_NCB_WRITE'] = value
            err = io.StringIO()
            with redirect_stderr(err):
                rc = S.main(['--data-dir', FIX])
            self.assertEqual(rc, 2, value)
            self.assertNotIn(_SECRET, err.getvalue())

    def test_refuses_when_secrets_missing(self):
        os.environ['APPSUMO_NCB_WRITE'] = 'true'
        os.environ['NCB_SECRET_KEY'] = _SECRET
        err = io.StringIO()
        with redirect_stderr(err):
            rc = S.main(['--data-dir', FIX, '--trigger', 'backfill'])
        self.assertEqual(rc, 2)
        self.assertNotIn(_SECRET, err.getvalue())
        self.assertIn('NCB_INSTANCE', err.getvalue())

    def test_dry_run_is_offline_even_when_writes_on(self):
        os.environ['APPSUMO_NCB_WRITE'] = 'true'
        os.environ['NCB_INSTANCE'] = _INSTANCE
        os.environ['NCB_SECRET_KEY'] = _SECRET

        def boom(*_a, **_k):
            raise AssertionError('network')

        S.NcbClient._urllib = boom
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            rc = S.main(['--data-dir', FIX, '--dry-run', '--trigger', 'backfill'])
        self.assertEqual(rc, 0)
        summary = json.loads(out.getvalue())
        self.assertTrue(summary['dry_run'])
        self.assertGreater(summary['ops'], 0)
        self.assertEqual(summary['run_trigger'], 'backfill')
        self.assertNotIn(_SECRET, out.getvalue() + err.getvalue())

    def test_host_allowlist(self):
        S.check_ncb_url('https://api.nocodebackend.com/read/deals?Instance=unit_instance')
        S.check_ncb_url('https://api.nocodebackend.com:443/update/deals/1')
        for bad in ('http://api.nocodebackend.com/read/deals',
                    'https://api.nocodebackend.com.evil.example/read/deals',
                    'https://evil.example/read/deals',
                    'https://user:pw@api.nocodebackend.com/read/deals',
                    'https://api.nocodebackend.com:8443/read/deals',
                    'https://api.nocodebackend.com/delete/deals/1'):
            with self.assertRaises(SystemExit):
                S.check_ncb_url(bad)

    def test_error_body_does_not_echo_the_key(self):
        def transport(_method, _url, _headers, _data):
            return 500, f'echo {_SECRET} {_INSTANCE} Bearer {_SECRET}'.encode()

        client = S.NcbClient(_INSTANCE, _SECRET, transport=transport)
        err = io.StringIO()
        with redirect_stderr(err):
            with self.assertRaises(SystemExit):
                client.request('GET', '/read/deals')
        text = err.getvalue()
        self.assertNotIn(_SECRET, text)
        self.assertNotIn(_INSTANCE, text)
        self.assertIn('HTTP 500', text)
        self.assertIn('[redacted]', text)

    def test_upsert_is_idempotent_and_uses_run_trigger(self):
        os.environ['APPSUMO_NCB_WRITE'] = 'true'
        os.environ['NCB_INSTANCE'] = _INSTANCE
        os.environ['NCB_SECRET_KEY'] = _SECRET
        fake = _FakeNcb()
        S.READ_LIMIT = 2
        S.NcbClient._urllib = lambda _self, method, url, headers, data: fake.transport(method, url, headers, data)
        out = io.StringIO()
        with redirect_stdout(out):
            self.assertEqual(S.main(['--data-dir', FIX, '--trigger', 'schedule']), 0)
        first = json.loads(out.getvalue())
        self.assertFalse(first['dry_run'])
        self.assertGreater(first['ops'], 0)
        self.assertEqual(fake.rows['runs'][0]['run_trigger'], 'schedule')
        self.assertNotIn('trigger', fake.rows['runs'][0])
        self.assertGreater(len(fake.rows['scores']), 0)
        for row in fake.rows['scores']:
            self.assertIn('route_score', row)
            self.assertNotIn('ROUTE', row)
            self.assertIsInstance(row['route'], str)
            self.assertIsInstance(row['route_score'], float)
        posts = len([c for c in fake.calls if c[0] == 'POST'])
        mark = len(fake.calls)
        out2 = io.StringIO()
        with redirect_stdout(out2):
            self.assertEqual(S.main(['--data-dir', FIX, '--trigger', 'schedule']), 0)
        second = json.loads(out2.getvalue())
        self.assertEqual(second['ops'], 0)
        self.assertEqual(len([c for c in fake.calls if c[0] == 'POST']), posts)
        pages = []
        for method, url, _headers, _data in fake.calls[mark:]:
            if method == 'GET' and urllib.parse.urlsplit(url).path == '/read/deals':
                q = urllib.parse.parse_qs(urllib.parse.urlsplit(url).query)
                self.assertEqual(q['limit'], ['2'])
                self.assertNotIn('_limit', q)
                self.assertNotIn('_offset', q)
                self.assertNotIn('_sort', q)
                pages.append(q['page'][0])
        self.assertEqual(pages, ['1', '2', '3'])
        joined = out.getvalue() + out2.getvalue()
        self.assertNotIn(_SECRET, joined)
        self.assertNotIn(_INSTANCE, joined)

    def test_shadow_workflow_gate(self):
        path = os.path.join(ROOT, '.github', 'workflows', 'appsumo-prefilter-shadow.yml')
        with open(path, encoding='utf-8') as f:
            text = f.read()
        self.assertIn('cron: "30 11 * * *"', text)
        self.assertIn('SHADOW: "1"', text)
        self.assertIn("!= \"true\"", text)
        self.assertLess(text.index('Auto-rollback a bad push'), text.index('Upsert snapshot to NCB'))
        self.assertIn('secrets.NCB_INSTANCE', text)
        self.assertIn('secrets.NCB_SECRET_KEY', text)
        with open(os.path.join(ROOT, 'pipeline', 'ncb_sync.py'), encoding='utf-8') as f:
            src = f.read()
        self.assertIn("NCB_ORIGIN = 'https://api.nocodebackend.com'", src)
        self.assertIn("os.environ.get('NCB_INSTANCE')", src)
        self.assertIn("os.environ.get('NCB_SECRET_KEY')", src)
        self.assertIsNone(S._NoRedirect().redirect_request(None, None, 302, 'found', {}, 'https://evil.example/'))

    def test_pagination_stops_on_has_more_or_empty_page(self):
        pages = {
            '1': {'data': [{'id': 1, 'slug': 'alpha'}], 'metadata': {'hasMore': True}},
            '2': {'data': [], 'metadata': {'hasMore': True}},
        }
        seen = []

        def transport(_method, url, _headers, _data):
            q = urllib.parse.parse_qs(urllib.parse.urlsplit(url).query)
            self.assertEqual(q['limit'], ['500'])
            self.assertNotIn('_offset', q)
            seen.append(q['page'][0])
            return 200, json.dumps(pages[q['page'][0]]).encode()

        client = S.NcbClient(_INSTANCE, _SECRET, transport=transport)
        rows = client.read_table('deals')
        self.assertEqual(seen, ['1', '2'])
        self.assertEqual([r['slug'] for r in rows], ['alpha'])

    def test_read_maps_route_score_and_legacy_route_column(self):
        def transport(_method, url, _headers, _data):
            q = urllib.parse.parse_qs(urllib.parse.urlsplit(url).query)
            self.assertEqual(q['limit'], ['500'])
            self.assertEqual(q['page'], ['1'])
            body = {'data': [
                {'id': 1, 'slug': 'alpha', 'route': 'api', 'route_score': 5},
                {'id': 2, 'slug': 'beta', 'route': 'csv', 'ROUTE': 3},
            ], 'metadata': {'hasMore': False}}
            return 200, json.dumps(body).encode()

        client = S.NcbClient(_INSTANCE, _SECRET, transport=transport)
        rows = client.read_table('scores')
        self.assertEqual([(r['route'], r['route_score']) for r in rows], [('api', 5.0), ('csv', 3.0)])
        self.assertTrue(all('ROUTE' not in r for r in rows))

    def test_pagination_caps_at_max_pages(self):
        S.MAX_PAGES = 2
        S.READ_LIMIT = 1

        def transport(_method, url, _headers, _data):
            page = urllib.parse.parse_qs(urllib.parse.urlsplit(url).query)['page'][0]
            body = {'data': [{'id': int(page), 'slug': 's' + page}], 'metadata': {'hasMore': True}}
            return 200, json.dumps(body).encode()

        client = S.NcbClient(_INSTANCE, _SECRET, transport=transport)
        err = io.StringIO()
        with redirect_stderr(err):
            with self.assertRaises(SystemExit):
                client.read_table('deals')
        self.assertIn('ran too long', err.getvalue())


class Backfill(unittest.TestCase):
    def test_dry_run_offline(self):
        env = os.environ.copy()
        env['APPSUMO_NCB_WRITE'] = 'true'
        env['NCB_SECRET_KEY'] = _SECRET
        env.pop('NCB_INSTANCE', None)
        script = os.path.join(ROOT, 'pipeline', 'backfill_from_branch.py')
        dry = subprocess.run([sys.executable, script, '--data-dir', FIX, '--dry-run'],
                             capture_output=True, text=True, env=env)
        self.assertEqual(dry.returncode, 0, dry.stderr)
        summary = json.loads(dry.stdout)
        self.assertTrue(summary['dry_run'])
        self.assertEqual(summary['run_trigger'], 'backfill')
        self.assertGreater(summary['ops'], 0)
        self.assertNotIn(_SECRET, dry.stdout + dry.stderr)
        refused = subprocess.run([sys.executable, script, '--data-dir', FIX],
                                 capture_output=True, text=True, env=env)
        self.assertEqual(refused.returncode, 2)
        self.assertNotIn(_SECRET, refused.stdout + refused.stderr)
        off = env.copy()
        off.pop('APPSUMO_NCB_WRITE', None)
        off['NCB_INSTANCE'] = _INSTANCE
        skipped = subprocess.run([sys.executable, script, '--data-dir', FIX],
                                 capture_output=True, text=True, env=off)
        self.assertEqual(skipped.returncode, 2)


class ScoresV8(V7ScoresOn):
    """v8.1 shadow scores: shape, idempotence, tolerant writes, and the APPSUMO_NCB_V8_WRITE gate."""

    KEYS = ('APPSUMO_NCB_WRITE', 'APPSUMO_NCB_V8_WRITE', 'NCB_INSTANCE', 'NCB_SECRET_KEY', 'EGRESS_LOG')

    def setUp(self):
        super().setUp()
        self._old = {k: os.environ.get(k) for k in self.KEYS}
        for k in self._old:
            os.environ.pop(k, None)
        self._urllib = S.NcbClient._urllib
        self._limit = S.READ_LIMIT

    def tearDown(self):
        S.NcbClient._urllib = self._urllib
        S.READ_LIMIT = self._limit
        for k, v in self._old.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v
        super().tearDown()

    def v8ops(self, state=None):
        return S.plan_v8(state or {}, snapshot())

    def test_rows_match_spec_and_derived_fields(self):
        rows = {o['fields']['slug']: o['fields'] for o in self.v8ops()}
        self.assertEqual(len(rows), 6)
        for row in rows.values():
            self.assertEqual(list(row), list(S.SCHEMA['scores_v8']['columns']))
            self.assertEqual(row['model'], 'v8.1')
            self.assertIs(row['is_latest'], True)
            self.assertEqual(len(row['score_sha']), 16)
        self.assertIs(rows['brainer']['delayed_unlock'], True)
        self.assertIs(rows['opengraph']['delayed_unlock'], False)
        # runtime is a label only (t878u): a local_only owned tool keeps its verdict
        self.assertEqual(rows['zerowork']['runtime_model'], 'local_only')
        self.assertEqual(rows['zerowork']['v8_verdict'], 'Owned')
        for row in rows.values():
            streams = row['potential_streams'] or ''
            if streams:
                self.assertTrue(streams.startswith(row['top_stream'] + ' '))
            self.assertIsInstance(row['v8_score'], float)

    def test_second_plan_is_empty_and_change_updates_in_place(self):
        ops = self.v8ops()
        state = S.apply_plan({}, ops)
        self.assertEqual(S.plan_v8(state, snapshot()), [])
        before = len(state['scores_v8'])
        fx = Fixture()
        try:
            fx.next_run()
            import csv
            p = fx.path('appsumo', 'reports', 'v8-master-scores.csv')
            with open(p, newline='') as f:
                rows = list(csv.DictReader(f))
            fields = list(rows[0])
            rows[0]['v8_score'] = '12.3'
            with open(p, 'w', newline='') as f:
                w = csv.DictWriter(f, fieldnames=fields)
                w.writeheader()
                w.writerows(rows)
            slug = rows[0]['slug']
            old = next(r for r in state['scores_v8'] if r['slug'] == slug)
            ops2 = S.plan_v8(state, snapshot(fx.dir))
            self.assertEqual(len(ops2), 1)
            op = ops2[0]
            self.assertEqual(op['op'], 'update')
            self.assertEqual(op['id'], old['id'])
            self.assertEqual(op['key'], [slug, old['run_id']])
            self.assertEqual(op['fields']['v8_score'], 12.3)
            self.assertEqual(op['fields']['run_id'], RUN2)
            self.assertEqual(op['fields']['is_latest'], True)
            self.assertNotEqual(op['fields']['score_sha'], old['score_sha'])
            self.assertIn('scored_at', op['fields'])
            st2 = S.apply_plan(state, ops2)
            kept = [r for r in st2['scores_v8'] if r['slug'] == slug]
            self.assertEqual(len(kept), 1)
            self.assertEqual(kept[0]['id'], old['id'])
            self.assertIs(kept[0]['is_latest'], True)
            self.assertEqual(kept[0]['run_id'], RUN2)
            self.assertEqual(kept[0]['v8_score'], 12.3)
            self.assertEqual(len(st2['scores_v8']), before)
            self.assertEqual(S.plan_v8(st2, snapshot(fx.dir)), [])
        finally:
            fx.close()

    def test_new_slug_is_still_a_create(self):
        ops = self.v8ops()
        self.assertTrue(ops)
        self.assertTrue(all(o['op'] == 'create' for o in ops))
        self.assertTrue(all(o['fields']['is_latest'] is True for o in ops))

    def test_latest_row_without_id_still_appends(self):
        state = S.apply_plan({}, self.v8ops())
        for r in state['scores_v8']:
            r.pop('id', None)
        fx = Fixture()
        try:
            fx.next_run()
            import csv
            p = fx.path('appsumo', 'reports', 'v8-master-scores.csv')
            with open(p, newline='') as f:
                rows = list(csv.DictReader(f))
            fields = list(rows[0])
            rows[0]['v8_score'] = '12.3'
            slug = rows[0]['slug']
            with open(p, 'w', newline='') as f:
                w = csv.DictWriter(f, fieldnames=fields)
                w.writeheader()
                w.writerows(rows)
            ops2 = S.plan_v8(state, snapshot(fx.dir))
            self.assertEqual([(o['op'], o['fields'].get('is_latest', o['fields'].get('slug'))) for o in ops2],
                             [('create', True), ('update', False)])
            self.assertEqual(ops2[0]['key'][0], slug)
            self.assertEqual(ops2[1]['fields'], {'is_latest': False})
        finally:
            fx.close()

    def test_historical_rows_stay_and_run_id_collision_keeps_current_key(self):
        state = S.apply_plan({}, self.v8ops())
        current = state['scores_v8'][0]
        slug = current['slug']
        historical = dict(current, id=9001, run_id=RUN2, is_latest=False, score_sha='0' * 16)
        state['scores_v8'].append(historical)
        fx = Fixture()
        try:
            fx.next_run()
            import csv
            p = fx.path('appsumo', 'reports', 'v8-master-scores.csv')
            with open(p, newline='') as f:
                rows = list(csv.DictReader(f))
            fields = list(rows[0])
            for r in rows:
                if r['slug'] == slug:
                    r['v8_score'] = '12.3'
            with open(p, 'w', newline='') as f:
                w = csv.DictWriter(f, fieldnames=fields)
                w.writeheader()
                w.writerows(rows)
            ops2 = S.plan_v8(state, snapshot(fx.dir))
            self.assertEqual(len(ops2), 1)
            self.assertEqual(ops2[0]['op'], 'update')
            self.assertEqual(ops2[0]['id'], current['id'])
            self.assertNotIn('run_id', ops2[0]['fields'])
            self.assertEqual(ops2[0]['fields']['is_latest'], True)
            st2 = S.apply_plan(state, ops2)
            self.assertEqual(sum(1 for r in st2['scores_v8'] if r['slug'] == slug), 2)
            latest = [r for r in st2['scores_v8'] if r['slug'] == slug and r['is_latest']]
            self.assertEqual(len(latest), 1)
            self.assertEqual(latest[0]['id'], current['id'])
            self.assertEqual(latest[0]['run_id'], current['run_id'])
            parked = next(r for r in st2['scores_v8'] if r['id'] == 9001)
            self.assertIs(parked['is_latest'], False)
            self.assertEqual(S.plan_v8(st2, snapshot(fx.dir)), [])
        finally:
            fx.close()

    def test_clip_bytes_never_splits_a_character(self):
        self.assertEqual(S.clip_bytes('ab\u00e9', 3), 'ab')
        self.assertEqual(S.clip_bytes('abc', 10), 'abc')
        self.assertIsNone(S.clip_bytes(None, 3))

    def _env(self, v8):
        os.environ['APPSUMO_NCB_WRITE'] = 'true'
        os.environ['NCB_INSTANCE'] = _INSTANCE
        os.environ['NCB_SECRET_KEY'] = _SECRET
        if v8 is not None:
            os.environ['APPSUMO_NCB_V8_WRITE'] = v8

    def _run(self, fake):
        S.NcbClient._urllib = lambda _self, method, url, headers, data: fake.transport(method, url, headers, data)
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            rc = S.main(['--data-dir', FIX, '--trigger', 'dispatch'])
        json.loads(out.getvalue())  # stdout stays one JSON summary
        self.assertNotIn(_SECRET, out.getvalue() + err.getvalue())
        return rc, err.getvalue()

    def test_gate_off_never_touches_scores_v8(self):
        for value in (None, 'false', 'True'):
            self._env(value)
            fake = _FakeNcb()
            rc, _ = self._run(fake)
            self.assertEqual(rc, 0)
            self.assertEqual(fake.rows['scores_v8'], [])
            self.assertFalse(any('scores_v8' in c[1] for c in fake.calls))
            self.assertGreater(len(fake.rows['scores']), 0)

    def test_gate_on_writes_once_and_reports(self):
        self._env('true')
        fake = _FakeNcb()
        rc, err = self._run(fake)
        self.assertEqual(rc, 0)
        self.assertEqual(len(fake.rows['scores_v8']), 6)
        report = json.loads(err[err.index('{'):])['scores_v8']
        self.assertEqual(report['create'], 6)
        self.assertEqual(report['verify']['is_latest_rows'], 6)
        self.assertEqual(report['verify']['spot']['zerowork']['runtime_model'], 'local_only')
        posts = len([c for c in fake.calls if c[0] == 'POST'])
        rc, _ = self._run(fake)
        self.assertEqual(rc, 0)
        self.assertEqual(len([c for c in fake.calls if c[0] == 'POST']), posts)

    def test_long_strings_are_truncated_not_fatal(self):
        self._env('true')
        fake = _FakeNcb()
        inner = fake.transport

        def strict(method, url, headers, data):
            if method == 'POST' and '/create/scores_v8' in url:
                body = json.loads(data.decode())
                if any(isinstance(v, str) and len(v) > 255 for v in body.values()):
                    return 422, b'{"message":"Data too long for column"}'
            return inner(method, url, headers, data)

        fake.transport = strict
        rc, err = self._run(fake)
        self.assertEqual(rc, 0)
        self.assertEqual(len(fake.rows['scores_v8']), 6)
        report = json.loads(err[err.index('{'):])['scores_v8']
        self.assertGreater(report['truncated'], 0)
        self.assertEqual(report['failed'], 0)
        for row in fake.rows['scores_v8']:
            self.assertTrue(all(len(v) <= 255 for v in row.values() if isinstance(v, str)))

    def test_rejected_rows_are_skipped_and_core_sync_kept(self):
        self._env('true')
        fake = _FakeNcb()
        inner = fake.transport

        def broken(method, url, headers, data):
            if method == 'POST' and '/create/scores_v8' in url and b'"zerowork"' in data:
                return 422, b'{"message":"bad row"}'
            return inner(method, url, headers, data)

        fake.transport = broken
        rc, err = self._run(fake)
        self.assertEqual(rc, 3)
        self.assertEqual(len(fake.rows['scores_v8']), 5)
        self.assertGreater(len(fake.rows['scores']), 0)
        report = json.loads(err[err.index('{'):err.rindex('}') + 1])['scores_v8']
        self.assertEqual(report['failed'], 1)
        self.assertFalse(report['stopped'])


    def test_named_column_is_cut_alone(self):
        self._env('true')
        fake = _FakeNcb()
        inner = fake.transport

        def strict(method, url, headers, data):
            if method == 'POST' and '/create/scores_v8' in url:
                body = json.loads(data.decode())
                if len(body.get('functions') or '') > 30:
                    return 422, b"{\"message\":\"Data too long for column 'functions' at row 1\"}"
            return inner(method, url, headers, data)

        fake.transport = strict
        rc, err = self._run(fake)
        self.assertEqual(rc, 0)
        wanted = {o['fields']['slug']: o['fields'] for o in self.v8ops()}
        for row in fake.rows['scores_v8']:
            self.assertLessEqual(len(row['functions'] or ''), 30)
            self.assertEqual(row['why'], wanted[row['slug']]['why'])
            self.assertEqual(row['potential_streams'], wanted[row['slug']]['potential_streams'])

    def test_known_limits_clip_but_hash_full_text(self):
        src = dict(snapshot()['v8'][0], deadline_et='x' * 120)
        row = S.build_score_v8(src, 'r1', '2026-12-01T00:00:00Z')
        self.assertEqual(len(row['deadline_et']), S.V8_LIMITS['deadline_et'])
        full = S.typed('scores_v8', {k: v for k, v in dict(row, deadline_et='x' * 120).items() if k != 'score_sha'})
        self.assertEqual(row['score_sha'], S.score_sha_v8(full))

    def test_truncated_rows_are_repaired_in_place_once(self):
        ops = self.v8ops()
        state = S.apply_plan({}, ops)
        for i, r in enumerate(state['scores_v8'], 1):
            r['id'] = i
        victim = state['scores_v8'][0]
        full_why = victim['why']
        victim['why'] = full_why[:20]
        victim['tag_source'] = 'normalized-by-ncb'  # not a prefix: never rewritten
        fix = S.plan_v8(state, snapshot())
        self.assertEqual(len(fix), 1)
        self.assertEqual(fix[0]['op'], 'update')
        self.assertEqual(fix[0]['fields'], {'why': full_why})
        self.assertEqual(fix[0]['id'], victim['id'])
        victim['why'] = full_why
        self.assertEqual(S.plan_v8(state, snapshot()), [])


class ScoresV82(unittest.TestCase):
    """v8.2 API lens columns: gated by APPSUMO_NCB_V8_API, five statuses only, pending rows carry no status."""

    API = {'api_status': 'api', 'api_score': '4.5', 'api_score_100': '90', 'api_unlock_tier': '1 Code',
           'api_tier_price': '49', 'api_note': 'REST API docs', 'api_source': 'https://vendor.test/docs/api',
           'api_verified_at': '2026-12-02T17:09:01Z', 'api_ltd_access': 'confirmed', 'api_basis': 'vendor_docs',
           'api_verify_state': 'verified', 'route_gate': '4.5', 'verdict_pre_owned': 'Watch', 'scoring_version': 'v8.2'}

    def tearDown(self):
        S.enable_v8_api(False)
        super().tearDown()

    def snap(self, **over):
        snap = snapshot()
        rows = []
        for i, r in enumerate(snap['v8']):
            r = dict(r, **self.API)
            r.pop('ROUTE', None)
            if i == 0:
                r.update(api_verify_state='pending', api_status='', api_score='', api_score_100='')
            r.update(over)
            rows.append(r)
        return dict(snap, v8=rows)

    def test_v81_shape_unchanged_when_gate_off(self):
        self.assertNotIn('api_status', S.SCHEMA['scores_v8']['columns'])
        self.assertEqual(len(S.SCHEMA['scores_v8']['columns']), 43)

    def test_v82_csv_refused_without_api_columns(self):
        with self.assertRaises(SystemExit):
            S.plan_v8({}, self.snap())

    def test_v82_rows_have_api_fields_and_model(self):
        S.enable_v8_api(True)
        rows = {o['fields']['slug']: o['fields'] for o in S.plan_v8({}, self.snap()) if o['op'] == 'create'}
        self.assertEqual(len(rows), 6)
        pend = [r for r in rows.values() if r['api_verify_state'] == 'pending']
        self.assertEqual(len(pend), 1)
        self.assertIsNone(pend[0]['api_status'])
        self.assertIsNone(pend[0]['api_score'])
        for r in rows.values():
            self.assertEqual(list(r), list(S.SCHEMA['scores_v8']['columns']))
            self.assertEqual(r['model'], 'v8.2')
            self.assertIn(r['api_status'], (None,) + S.API_STATUSES)
            if r['api_verify_state'] == 'verified':
                self.assertEqual(r['api_score'], 4.5)
                self.assertEqual(r['api_score_100'], 90)
                self.assertEqual(r['api_verified_at'], '2026-12-02')
        state = S.apply_plan({}, S.plan_v8({}, self.snap()))
        self.assertEqual(S.plan_v8(state, self.snap()), [])

    def test_unknown_status_is_rejected(self):
        S.enable_v8_api(True)
        with self.assertRaises(ValueError):
            S.plan_v8({}, self.snap(api_status='unknown'))

    def test_gate_columns_off_keep_api_shape(self):
        S.enable_v8_api(True)
        cols = S.SCHEMA['scores_v8']['columns']
        self.assertNotIn('gate_status', cols)
        self.assertEqual(len(cols), 43 + len(S.V8_API_MAP))

    def test_gate_columns_on_are_mapped_and_clipped(self):
        S.enable_v8_api(True)
        S.enable_v8_gates(True)
        try:
            over = {'ai_key_requirement': 'byok_required', 'gate_status': 'verified', 'gate_cap': 'Watch',
                    'gate_reasons': 'x' * 900, 'overlap_level': 'heavy', 'feature_plan_lock': 'assistant_access:other_plan:Cloud'}
            rows = [o['fields'] for o in S.plan_v8({}, self.snap(**over)) if o['op'] == 'create']
            self.assertEqual(len(rows), 6)
            for r in rows:
                self.assertEqual(list(r), list(S.SCHEMA['scores_v8']['columns']))
                self.assertEqual(r['ai_key_requirement'], 'byok_required')
                self.assertEqual(r['gate_cap'], 'Watch')
                self.assertEqual(len(r['gate_reasons']), 500)
            state = S.apply_plan({}, S.plan_v8({}, self.snap(**over)))
            self.assertEqual(S.plan_v8(state, self.snap(**over)), [])
        finally:
            S.enable_v8_gates(False)

    def test_verify_reports_api_counts(self):
        S.enable_v8_api(True)
        state = S.apply_plan({}, S.plan_v8({}, self.snap()))
        check = S.verify_v8(state['scores_v8'])
        self.assertEqual(check['unknown_latest'], 0)
        self.assertEqual(check['api_verify_state_latest'], {'pending': 1, 'verified': 5})
        self.assertEqual(check['model_latest'], {'v8.2': 6})


class MergeApiCache(unittest.TestCase):
    def test_newest_wins_and_queue_drops_verified(self):
        sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'tools'))
        import merge_api_cache as M
        base = {'records': {'a': {'api_status': 'api', 'api_verified_at': '2026-12-01T00:00:00Z'},
                            'b': {'api_status': 'unknown', 'api_verified_at': '2026-12-01T00:00:00Z'}}}
        shard = {'records': {'a': {'api_status': 'no_api', 'api_verified_at': '2026-12-02T00:00:00Z'},
                             'c': {'api_status': 'mcp', 'api_verified_at': '2026-12-02T00:00:00Z'}}}
        recs, queue, dropped = M.merge(base, [shard], [[{'slug': 'c', 'last_try': 'x'}, {'slug': 'd', 'last_try': 'y'}]])
        self.assertEqual(recs['a']['api_status'], 'no_api')
        self.assertNotIn('b', recs)
        self.assertEqual(dropped, 1)
        self.assertEqual([q['slug'] for q in queue], ['d'])


if __name__ == '__main__':
    unittest.main()


class V7ScoresStopped(unittest.TestCase):
    """Dec 17 2026: James chose to stop saving the old v7 scores rows (WRITE_V7_SCORES = False)."""

    def test_default_is_off(self):
        self.assertIs(S.WRITE_V7_SCORES, False)

    def test_scores_omitted_from_core_tables_while_v7_writes_are_off(self):
        self.assertNotIn('scores', S.core_tables())
        self.assertNotIn('scores_v8', S.core_tables())
        self.assertIn('deals', S.core_tables())
        S.WRITE_V7_SCORES = True
        try:
            self.assertIn('scores', S.core_tables())
            self.assertNotIn('scores_v8', S.core_tables())
        finally:
            S.WRITE_V7_SCORES = False
        self.assertNotIn('scores', S.core_tables())

    def test_live_sync_never_reads_scores_and_v8_upsert_is_idempotent(self):
        keys = ('APPSUMO_NCB_WRITE', 'APPSUMO_NCB_V8_WRITE', 'NCB_INSTANCE', 'NCB_SECRET_KEY')
        old = {k: os.environ.get(k) for k in keys}
        saved_transport = S.NcbClient._urllib
        try:
            os.environ['APPSUMO_NCB_WRITE'] = 'true'
            os.environ['APPSUMO_NCB_V8_WRITE'] = 'true'
            os.environ['NCB_INSTANCE'] = _INSTANCE
            os.environ['NCB_SECRET_KEY'] = _SECRET
            fake = _FakeNcb()
            S.NcbClient._urllib = lambda _self, method, url, headers, data: fake.transport(method, url, headers, data)
            out, err = io.StringIO(), io.StringIO()
            with redirect_stdout(out), redirect_stderr(err):
                self.assertEqual(S.main(['--data-dir', FIX, '--trigger', 'schedule']), 0)
            paths = [urllib.parse.urlsplit(url).path for method, url, _h, _d in fake.calls]
            self.assertNotIn('/read/scores', paths)
            self.assertNotIn('/create/scores', paths)
            self.assertFalse(any(p.startswith('/update/scores/') for p in paths))
            self.assertIn('/read/deals', paths)
            self.assertIn('/read/scores_v8', paths)
            self.assertEqual(fake.rows['scores'], [])
            self.assertEqual(len(fake.rows['scores_v8']), 6)
            self.assertTrue(all(r['is_latest'] is True for r in fake.rows['scores_v8']))
            posts = len([c for c in fake.calls if c[0] == 'POST'])
            out2, err2 = io.StringIO(), io.StringIO()
            with redirect_stdout(out2), redirect_stderr(err2):
                self.assertEqual(S.main(['--data-dir', FIX, '--trigger', 'schedule']), 0)
            second = json.loads(out2.getvalue())
            self.assertEqual(second['ops'], 0)
            self.assertEqual(len([c for c in fake.calls if c[0] == 'POST']), posts)
            report = json.loads(err2.getvalue()[err2.getvalue().index('{'):])['scores_v8']
            self.assertEqual(report['planned'], 0)
            self.assertEqual(report['create'], 0)
            self.assertEqual(report['update'], 0)
            self.assertEqual(len(fake.rows['scores_v8']), 6)
            self.assertNotIn(_SECRET, out.getvalue() + err.getvalue() + out2.getvalue() + err2.getvalue())
        finally:
            S.NcbClient._urllib = saved_transport
            S.WRITE_V7_SCORES = False
            for k, v in old.items():
                if v is None:
                    os.environ.pop(k, None)
                else:
                    os.environ[k] = v

    def test_live_score_change_puts_the_same_scores_v8_row(self):
        keys = ('APPSUMO_NCB_WRITE', 'APPSUMO_NCB_V8_WRITE', 'NCB_INSTANCE', 'NCB_SECRET_KEY')
        old = {k: os.environ.get(k) for k in keys}
        saved_transport = S.NcbClient._urllib
        fx = Fixture()
        try:
            os.environ['APPSUMO_NCB_WRITE'] = 'true'
            os.environ['APPSUMO_NCB_V8_WRITE'] = 'true'
            os.environ['NCB_INSTANCE'] = _INSTANCE
            os.environ['NCB_SECRET_KEY'] = _SECRET
            fake = _FakeNcb()
            S.NcbClient._urllib = lambda _self, method, url, headers, data: fake.transport(method, url, headers, data)
            with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
                self.assertEqual(S.main(['--data-dir', FIX, '--trigger', 'schedule']), 0)
            ids = {r['slug']: r['id'] for r in fake.rows['scores_v8']}
            fx.next_run()
            import csv
            p = fx.path('appsumo', 'reports', 'v8-master-scores.csv')
            with open(p, newline='') as f:
                rows = list(csv.DictReader(f))
            fields = list(rows[0])
            slug = rows[0]['slug']
            rows[0]['v8_score'] = '12.3'
            with open(p, 'w', newline='') as f:
                w = csv.DictWriter(f, fieldnames=fields)
                w.writeheader()
                w.writerows(rows)
            before_posts = len([c for c in fake.calls if c[0] == 'POST' and '/scores_v8' in c[1]])
            err = io.StringIO()
            with redirect_stdout(io.StringIO()), redirect_stderr(err):
                self.assertEqual(S.main(['--data-dir', fx.dir, '--trigger', 'schedule']), 0)
            self.assertEqual(len(fake.rows['scores_v8']), 6)
            self.assertEqual(len([c for c in fake.calls if c[0] == 'POST' and '/scores_v8' in c[1]]), before_posts)
            puts = [c for c in fake.calls if c[0] == 'PUT' and f'/update/scores_v8/{ids[slug]}' in c[1]]
            self.assertEqual(len(puts), 1)
            body = json.loads(puts[0][3].decode())
            self.assertEqual(body['v8_score'], 12.3)
            self.assertEqual(body['is_latest'], True)
            self.assertEqual(body['run_id'], RUN2)
            stored = next(r for r in fake.rows['scores_v8'] if r['slug'] == slug)
            self.assertEqual(stored['id'], ids[slug])
            self.assertEqual(stored['v8_score'], 12.3)
            self.assertIs(stored['is_latest'], True)
            paths = [urllib.parse.urlsplit(url).path for _m, url, _h, _d in fake.calls]
            self.assertNotIn('/read/scores', paths)
        finally:
            S.NcbClient._urllib = saved_transport
            fx.close()
            for k, v in old.items():
                if v is None:
                    os.environ.pop(k, None)
                else:
                    os.environ[k] = v

    def test_inplace_update_uses_truncation_retry(self):
        fake = _FakeNcb()
        inner = fake.transport

        def strict(method, url, headers, data):
            if method == 'PUT' and '/update/scores_v8/' in url:
                body = json.loads(data.decode())
                if len(body.get('why') or '') > 255:
                    return 422, b'{"message":"Data too long for column"}'
            return inner(method, url, headers, data)

        fake.transport = strict
        fake.rows['scores_v8'] = [{'id': 7, 'slug': 'brainer', 'why': 'short', 'is_latest': True}]
        client = S.NcbClient(_INSTANCE, _SECRET, transport=fake.transport)
        op = {'op': 'update', 'table': 'scores_v8', 'key': ['brainer', 'r1'], 'id': 7,
              'fields': {'why': 'y' * 400, 'is_latest': True, 'score_sha': 'abcd' * 4}}
        res = client.apply_tolerant([op])
        self.assertEqual(res['failed'], 0)
        self.assertEqual(res['update'], 1)
        self.assertGreater(res['truncated'], 0)
        self.assertLessEqual(len(fake.rows['scores_v8'][0]['why']), 255)
        self.assertEqual(fake.rows['scores_v8'][0]['score_sha'], 'abcd' * 4)
        self.assertIs(fake.rows['scores_v8'][0]['is_latest'], True)

    def test_first_sync_writes_no_scores_rows_but_keeps_current_tables(self):
        ops = S.plan_sync({}, snapshot())
        c = counts(ops)
        self.assertEqual(c['scores'], 0)
        self.assertEqual([o for o in ops if o['table'] == 'scores'], [])
        self.assertEqual(c['deals'], 6)
        self.assertEqual(c['deal_details'], 6)
        self.assertEqual(c['price_history'], 6)
        self.assertEqual(c['runs'], 1)

    def test_v7_change_writes_no_scores_rows_or_v7_events(self):
        fx = Fixture()
        try:
            S.WRITE_V7_SCORES = True
            st = S.apply_plan({}, S.plan_sync({}, snapshot(fx.dir)))
            S.WRITE_V7_SCORES = False
            fx.next_run()
            before = copy.deepcopy(st.get('scores'))
            import csv
            p = fx.path('appsumo', 'reports', 'v7-master-scores.csv')
            with open(p, newline='') as f:
                rows = list(csv.DictReader(f))
                fields = list(rows[0].keys())
            for r in rows:
                if r['slug'] == 'apix-drive':
                    r['v7_verdict'] = 'Skip'
            with open(p, 'w', newline='') as f:
                w = csv.DictWriter(f, fieldnames=fields)
                w.writeheader()
                w.writerows(rows)
            ops = S.plan_sync(st, snapshot(fx.dir, RUN2))
            self.assertEqual([o for o in ops if o['table'] == 'scores'], [])
            self.assertEqual([o for o in ops if o['table'] == 'events'
                              and o['row'].get('kind') in ('verdict_change', 'score_change')], [])
            st2 = S.apply_plan(st, ops)
            self.assertEqual(st2.get('scores'), before)  # existing v7 rows kept untouched
        finally:
            S.WRITE_V7_SCORES = False
            shutil.rmtree(fx.dir, ignore_errors=True)
