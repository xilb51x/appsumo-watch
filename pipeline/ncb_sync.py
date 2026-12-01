#!/usr/bin/env python3
"""ncb_sync.py - turn one appsumo-data snapshot into idempotent NCB upserts.

Standard library only. Deterministic.

    python3 pipeline/ncb_sync.py --data-dir DIR --dry-run [--state STATE.json]
        [--write-state OUT.json] [--plan-out PLAN.json] [--run-id ID] [--trigger KIND]
        [--only-slug SLUG]
    python3 pipeline/ncb_sync.py --data-dir DIR [--run-id ID] [--trigger KIND] [--only-slug SLUG]
    python3 pipeline/ncb_sync.py --record-event investigate_failed --only-slug SLUG --run-id ID

--dry-run never opens a socket. Without it, writes happen only when the environment
variable APPSUMO_NCB_WRITE is exactly "true". The writer then reads NCB_INSTANCE and
NCB_SECRET_KEY and talks only to https://api.nocodebackend.com. Keys are never printed.

DIR has the appsumo-data branch layout (appsumo/deal-db/seen.json, raw/, new/<date>/,
appsumo/reports/v7-master-scores.csv and v6-master-scores.csv, appsumo/capabilities.csv,
runs/<date>/<run_id>/manifest.json, shadow/latest-manifest.json).

STATE is the current table contents ({table: [row, ...]}); empty when omitted. On a real
write the current rows are read from NCB instead. The plan is a list of create/update
operations that brings that state in line with DIR. Applying the plan and running again
gives an empty plan (spec acceptance test 2). Only changed values add price_history and
events rows (test 3).

Table and column definitions: SCHEMA below, documented in pipeline/schema/ncb-schema.md.
The runs column is run_trigger (NCB rejected the MySQL reserved word trigger).
"""
import argparse, csv, glob, hashlib, json, os, re, sys, time, urllib.error, urllib.parse, urllib.request
from datetime import datetime, timezone

MODEL = 'v7'
REPO = 'xilb51x/appsumo-watch'

# v7 output columns, in order (scripts/appsumo/v7/score_v7.py).
V7_COLUMNS = ['rank_v7', 'rank_v6', 'rank_move', 'slug', 'name', 'url', 'plus_price', 'v7_verdict', 'v7_score',
              'v7_grade', 'verdict_basis', 'v6_verdict', 'v6_score', 'H90_0_90d', 'H12_6_12mo', 'H36_2_3y',
              'ROUTE', 'PRODUCE', 'GAP', 'PASSIVE', 'PROOF', 'RISK', 'BREADTH', 'cbdo_potential', 'route', 'theme',
              'theme_confidence', 'asset_classes', 'appsumo_reviews', 'appsumo_rating', 'listing_type',
              'budget_fit', 'runtime_note', 'bots_that_gain', 'side_hustle_angle', 'owned_in_theme', 'deadline_et']
V7_INT = {'rank_v7', 'rank_v6', 'rank_move', 'appsumo_reviews'}
V7_NUM = {'plus_price', 'v7_score', 'v6_score', 'H90_0_90d', 'H12_6_12mo', 'H36_2_3y', 'ROUTE', 'PRODUCE', 'GAP',
          'PASSIVE', 'PROOF', 'RISK', 'BREADTH', 'cbdo_potential', 'appsumo_rating'}
RANK_COLUMNS = ('rank_v7', 'rank_v6', 'rank_move')  # move daily; updated in place, never a new score row

# owned_tools: only these capabilities.csv columns are ever read into a row (CTO, bridge task 107 C).
OWNED_ALLOWED = ['name', 'tier_owned', 'plan_limits', 'key_features', 'api_available', 'api_in_ltd', 'best_use',
                 'bots', 'capability_pool', 'usefulness_rerated', 'appsumo_url', 'vendor_url', 'verified_date']
OWNED_NEVER = {'codes', 'auth', 'sign_in_methods', 'access_notes'}
EMAIL_RE = re.compile(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}|<proxied-alias-redacted>')
SLUG_RE = re.compile(r'^[a-z0-9-]{1,80}$')
PRODUCT_URL_RE = re.compile(r'appsumo\.com/products/([a-z0-9-]{1,80})/?')

T, N, I, B, D = 'text', 'number', 'int', 'bool', 'datetime'
SCHEMA = {
    'deals': {
        'key': ('slug',),
        'columns': {
            'slug': T, 'name': T, 'url': T, 'listing_type': T, 'category': T, 'theme': T, 'price': N,
            'original_price': N, 'plus_price': N, 'refundable_days': I, 'average_rating': N, 'review_count': I,
            'deal_status': T, 'browse_status': T, 'is_labs': B, 'has_ended': B, 'is_ending_soon': B,
            'deadline_et': T, 'deadline_iso': D, 'first_seen_at': D, 'last_seen_at': D, 'last_fetched_at': D,
            'source': T, 'vendor_url': T, 'raw_sha256': T},
    },
    'deal_details': {
        'key': ('slug',),
        'columns': {
            'slug': T, 'top_reviews_json': T, 'reviews_summary': T, 'qa_red_flags_json': T, 'faq_count': I,
            'v6_why': T, 'v6_missing_piece': T, 'v6_argue_against': T, 'v6_refund_or_cancel': T,
            'v6_first_scored': T, 'v6_last_scored': T},
    },
    'scores': {
        'key': ('slug', 'run_id'),
        # route_score holds the v7 ROUTE number. NCB MySQL lowercases column names, so a
        # column named ROUTE would collide with the route string.
        'columns': dict(
            {('route_score' if c == 'ROUTE' else c): (I if c in V7_INT else N if c in V7_NUM else T)
             for c in V7_COLUMNS},
            run_id=T, scored_at=D, model=T, is_latest=B, score_sha=T),
    },
    'price_history': {
        'key': ('slug', 'run_id'),
        'columns': {'slug': T, 'observed_at': D, 'price': N, 'plus_price': N, 'original_price': N, 'run_id': T},
    },
    'events': {
        'key': ('slug', 'kind', 'run_id', 'field'),
        'columns': {'slug': T, 'at': D, 'kind': T, 'field': T, 'old_value': T, 'new_value': T, 'run_id': T,
                    'note': T},
    },
    'owned_tools': {
        'key': ('name',),
        'columns': dict({c: T for c in OWNED_ALLOWED}, usefulness_rerated=N, slug=T, codes_count=I,
                        purchase_date=D, refund_by=D),
    },
    'runs': {
        'key': ('run_id',),
        # run_trigger: NCB rejected the column name "trigger" (MySQL reserved word).
        'columns': {'run_id': T, 'workflow': T, 'run_trigger': T, 'started_at': D, 'finished_at': D, 'ok': B,
                    'new_count': I, 'changed_count': I, 'rc_json': T, 'artifact_url': T},
    },
}
TABLES = list(SCHEMA)
EVENT_KINDS = ('new_deal', 'price_change', 'verdict_change', 'score_change', 'ended', 'reappeared', 'deadline_set',
               'investigate_requested', 'investigate_done', 'investigate_failed')
TRIGGERS = ('schedule', 'dispatch', 'investigate', 'backfill')
PRICE_FIELDS = ('price', 'plus_price', 'original_price')


# ---------- value helpers ----------
def to_utc(value):
    """ISO datetime with any offset form -> 'YYYY-MM-DDTHH:MM:SSZ'. A bare date stays 'YYYY-MM-DD'
    and a datetime without an offset becomes None, so no timezone is ever guessed."""
    if value in (None, ''):
        return None
    s = str(value).strip()
    if re.fullmatch(r'\d{4}-\d{2}-\d{2}', s):
        return s
    try:
        dt = datetime.fromisoformat(s.replace('Z', '+00:00'))
    except ValueError:
        return None
    if dt.tzinfo is None:
        return None  # never guess a timezone
    return dt.astimezone(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')


def num(v):
    if v in (None, ''):
        return None
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


def integer(v):
    f = num(v)
    return None if f is None else int(round(f))


def boolean(v):
    if v in (None, ''):
        return None
    if isinstance(v, bool):
        return v
    return str(v).strip().lower() in ('true', '1', 'yes')


def coerce(kind, v):
    if kind == N:
        return num(v)
    if kind == I:
        return integer(v)
    if kind == B:
        return boolean(v)
    if kind == D:
        return to_utc(v)
    return None if v is None else str(v)


def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()


def canon(obj):
    return json.dumps(obj, sort_keys=True, separators=(',', ':'), ensure_ascii=False)


def scrub(text):
    """Remove email addresses and alias placeholders from free text."""
    return None if text is None else EMAIL_RE.sub('[redacted]', text)


def scrub_tree(value):
    """Scrub emails in every string inside a JSON-able value."""
    if isinstance(value, str):
        return scrub(value)
    if isinstance(value, list):
        return [scrub_tree(v) for v in value]
    if isinstance(value, dict):
        return {k: scrub_tree(v) for k, v in value.items()}
    return value


# ---------- reading the snapshot ----------
def read_csv(path):
    if not os.path.exists(path):
        return []
    with open(path, encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


def read_json(path, default=None):
    if not os.path.exists(path):
        return default
    with open(path, encoding='utf-8') as f:
        return json.load(f)


def newest_details(data_dir):
    """slug -> (detail dict, sha256 of file bytes). Newest fetched_at wins across raw/ and new/<date>/."""
    best = {}
    base = os.path.join(data_dir, 'appsumo', 'deal-db')
    paths = glob.glob(os.path.join(base, 'raw', '*.json')) + glob.glob(os.path.join(base, 'new', '*', '*.json'))
    for p in sorted(paths):
        slug = os.path.basename(p)[:-5]
        if not SLUG_RE.match(slug):
            continue
        with open(p, 'rb') as f:
            raw = f.read()
        try:
            d = json.loads(raw)
        except ValueError:
            continue
        if not isinstance(d, dict):
            continue
        at = to_utc(d.get('fetched_at')) or ''
        if slug not in best or at >= best[slug][2]:
            best[slug] = (d, sha256_bytes(raw), at)
    return {s: (d, h) for s, (d, h, _) in best.items()}


def load_snapshot(data_dir, run_id=None, trigger=None):
    seen = read_json(os.path.join(data_dir, 'appsumo', 'deal-db', 'seen.json'), {}) or {}
    latest = read_json(os.path.join(data_dir, 'shadow', 'latest-manifest.json'), {}) or {}
    run_id = str(run_id or latest.get('run_id') or '')
    if not run_id:
        raise SystemExit('no run id: pass --run-id or provide shadow/latest-manifest.json')
    manifest = latest if str(latest.get('run_id')) == run_id else None
    if manifest is None:
        hits = glob.glob(os.path.join(data_dir, 'runs', '*', run_id, 'manifest.json'))
        manifest = read_json(hits[0], {}) if hits else {}
    return {
        'seen': seen.get('deals', {}),
        'details': newest_details(data_dir),
        'v7': read_csv(os.path.join(data_dir, 'appsumo', 'reports', 'v7-master-scores.csv')),
        'v6': {r['slug']: r for r in read_csv(os.path.join(data_dir, 'appsumo', 'reports', 'v6-master-scores.csv'))},
        'capabilities': os.path.join(data_dir, 'appsumo', 'capabilities.csv'),
        'run_id': run_id,
        'manifest': manifest,
        'trigger': trigger,
    }


# ---------- building desired rows ----------
def build_deal(slug, seen, detail, detail_sha, v7row):
    seen = seen or {}
    detail = detail or {}
    v7row = v7row or {}
    tax = detail.get('taxonomy') or {}
    is_labs = seen.get('is_labs')
    row = {
        'slug': slug,
        'name': seen.get('name') or detail.get('name') or v7row.get('name'),
        'url': v7row.get('url') or detail.get('url') or f'https://appsumo.com/products/{slug}/',
        'listing_type': detail.get('listing_type') or v7row.get('listing_type'),
        'category': tax.get('category') or seen.get('subcategory'),
        'theme': v7row.get('theme'),
        'price': seen.get('price', detail.get('price')),
        'original_price': detail.get('original_price'),
        'plus_price': seen.get('plus_price'),
        'refundable_days': detail.get('refundable_days'),
        'average_rating': seen.get('rating', detail.get('average_rating')),
        'review_count': seen.get('reviews', detail.get('review_count')),
        'deal_status': detail.get('deal_status'),
        'browse_status': seen.get('status'),
        'is_labs': is_labs,
        'has_ended': detail.get('has_ended'),
        'is_ending_soon': seen.get('ending_soon', detail.get('is_ending_soon')),
        'deadline_et': v7row.get('deadline_et'),
        'deadline_iso': seen.get('end_date') or (detail.get('dates') or {}).get('end_date'),
        'first_seen_at': seen.get('first_seen'),
        'last_seen_at': seen.get('last_seen'),
        'last_fetched_at': detail.get('fetched_at'),
        'source': 'esbrowse_radar' if is_labs else ('esbrowse_main' if seen else 'product_page'),
        'vendor_url': detail.get('product_url'),
        'raw_sha256': detail_sha or sha256_bytes(canon(seen).encode()),
    }
    return typed('deals', row)


def build_details(slug, detail, v6row):
    detail = detail or {}
    v6row = v6row or {}
    reviews = [scrub_tree({k: r.get(k) for k in ('title', 'created', 'rating', 'text')}) for r in
               (detail.get('top_reviews') or [])[:5]]
    flags = detail.get('qa_red_flags')
    row = {
        'slug': slug,
        'top_reviews_json': canon(reviews) if reviews else None,
        'reviews_summary': scrub(detail.get('reviews_summary') or None),
        'qa_red_flags_json': canon(scrub_tree(flags)) if flags else None,
        'faq_count': len(detail.get('faqs') or []) if detail else None,
        'v6_why': scrub(v6row.get('why') or None),
        'v6_missing_piece': scrub(v6row.get('missing_piece') or None),
        'v6_argue_against': scrub(v6row.get('argue_against') or None),
        'v6_refund_or_cancel': scrub(v6row.get('refund_or_cancel') or None),
        'v6_first_scored': scrub(v6row.get('first_scored') or None),
        'v6_last_scored': scrub(v6row.get('last_scored') or None),
    }
    return typed('deal_details', row)


def build_score(v7row, run_id, scored_at):
    row = {c: v7row.get(c) for c in V7_COLUMNS}
    row['route_score'] = row.pop('ROUTE')
    row = typed('scores', dict(row, run_id=run_id, scored_at=scored_at, model=MODEL, is_latest=True))
    row['score_sha'] = score_sha(row)
    return row


def score_sha(row):
    """Hash v7 columns except ranks. The numeric route score is stored as route_score."""
    body = {}
    for c in V7_COLUMNS:
        if c in RANK_COLUMNS:
            continue
        body[c] = row.get('route_score') if c == 'ROUTE' else row.get(c)
    return sha256_bytes(canon(body).encode())[:16]


def build_owned(path):
    rows = []
    for src in read_csv(path):
        out = {c: (scrub(src.get(c)) or None) for c in OWNED_ALLOWED}
        if not out['name']:
            continue
        codes = src.get('codes') or ''  # counted, never stored or printed
        out['codes_count'] = len([c for c in re.split(r'[;,|\n]+', codes) if c.strip()])
        m = PRODUCT_URL_RE.search(out.get('appsumo_url') or '')
        out['slug'] = m.group(1) if m else None
        out['purchase_date'] = None  # no verified source yet (spec section 4)
        out['refund_by'] = None
        rows.append(typed('owned_tools', out))
    return rows


def build_run(snapshot, trigger, new_count, changed_count):
    m = snapshot['manifest'] or {}
    rcs = {k: v for k, v in m.items() if k.endswith('_rc')}
    wf = m.get('workflow_ref') or ''
    wf = wf.split('@')[0].split('/')[-1] if wf else None
    run_id = snapshot['run_id']
    return typed('runs', {
        'run_id': run_id,
        'workflow': wf,
        'run_trigger': trigger,
        'started_at': m.get('started_et'),
        'finished_at': m.get('ended_et'),
        'ok': all(v == 0 for v in rcs.values()) if rcs else None,
        'new_count': new_count,
        'changed_count': changed_count,
        'rc_json': canon(rcs) if rcs else None,
        'artifact_url': f'https://github.com/{REPO}/actions/runs/{run_id}' if run_id.isdigit() else None,
    })


def typed(table, row):
    cols = SCHEMA[table]['columns']
    extra = set(row) - set(cols)
    if extra:
        raise ValueError(f'{table}: columns not in schema: {sorted(extra)}')
    return {c: coerce(k, row.get(c)) for c, k in cols.items()}


# ---------- diffing ----------
def keyof(table, row):
    return tuple(row.get(k) for k in SCHEMA[table]['key'])


def index(state, table):
    return {keyof(table, r): r for r in state.get(table, [])}


def latest_by_slug(rows, order_field):
    out = {}
    for r in sorted(rows, key=lambda r: (r.get(order_field) or '', r.get('id') or 0)):
        out[r['slug']] = r
    return out


def same(a, b):
    """Equal, with a small tolerance for floats that come back from JSON or MySQL."""
    if a == b:
        return True
    if isinstance(a, bool) or isinstance(b, bool):
        return False
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        return abs(float(a) - float(b)) < 1e-6
    return False


def changed_fields(old, new, ignore=()):
    return {c: v for c, v in new.items() if c not in ignore and not same(old.get(c), v)}


def fmt(v):
    return None if v is None else (('%g' % v) if isinstance(v, float) else str(v))


def plan_sync(state, snapshot, trigger='schedule', only_slug=None):
    if trigger not in TRIGGERS:
        raise ValueError(f'trigger must be one of {TRIGGERS}')
    if only_slug is not None and not SLUG_RE.fullmatch(only_slug):
        print('invalid slug', file=sys.stderr)
        raise SystemExit(2)
    if trigger == 'investigate' and only_slug is None:
        print('investigate requires one slug', file=sys.stderr)
        raise SystemExit(2)
    run_id = snapshot['run_id']
    run_at = to_utc((snapshot['manifest'] or {}).get('ended_et')) or to_utc(
        (snapshot['manifest'] or {}).get('started_et'))
    if not run_at:
        raise SystemExit(f'run {run_id}: manifest has no started_et/ended_et')
    ops = []

    def create(table, row):
        ops.append({'op': 'create', 'table': table, 'key': list(keyof(table, row)), 'fields': row})

    def update(table, old, fields):
        if fields:
            ops.append({'op': 'update', 'table': table, 'key': list(keyof(table, old)), 'id': old.get('id'),
                        'fields': fields})

    def event(slug, kind, field=None, old=None, new=None, at=None, note=None):
        assert kind in EVENT_KINDS
        row = typed('events', {'slug': slug, 'at': at or run_at, 'kind': kind, 'field': field,
                               'old_value': fmt(old), 'new_value': fmt(new), 'run_id': run_id, 'note': note})
        if keyof('events', row) not in existing_events:
            existing_events.add(keyof('events', row))
            create('events', row)

    existing_events = set(index(state, 'events'))
    v7 = {r['slug']: r for r in snapshot['v7'] if SLUG_RE.match(r.get('slug') or '')}
    seen, details = snapshot['seen'], snapshot['details']
    slugs = sorted(s for s in set(seen) | set(v7) if SLUG_RE.match(s))
    if only_slug is not None:
        if only_slug not in slugs:
            print('slug not in snapshot', file=sys.stderr)
            raise SystemExit(2)
        slugs = [only_slug]

    deals = index(state, 'deals')
    dets = index(state, 'deal_details')
    last_price = latest_by_slug(state.get('price_history', []), 'observed_at')
    price_keys = set(index(state, 'price_history'))
    latest_score = {r['slug']: r for r in state.get('scores', []) if r.get('is_latest')}
    score_keys = set(index(state, 'scores'))
    new_count = changed_count = 0

    for slug in slugs:
        d, dsha = details.get(slug, (None, None))
        want = build_deal(slug, seen.get(slug), d, dsha, v7.get(slug))
        have = deals.get((slug,))
        if have is None:
            create('deals', want)
            new_count += 1
            event(slug, 'new_deal', new=want['name'], at=want['first_seen_at'] if want['first_seen_at'] else None,
                  note=want['source'])
            if want['deadline_iso']:
                event(slug, 'deadline_set', 'deadline_iso', None, want['deadline_iso'])
        else:
            diff = changed_fields(have, want, ignore=('slug',))
            if diff:
                update('deals', have, diff)
                changed_count += 1
            if have.get('browse_status') != 'gone' and want['browse_status'] == 'gone':
                event(slug, 'ended', 'browse_status', have.get('browse_status'), 'gone')
            if not have.get('has_ended') and want['has_ended']:
                event(slug, 'ended', 'has_ended', have.get('has_ended'), True)
            if have.get('browse_status') == 'gone' and want['browse_status'] == 'current':
                event(slug, 'reappeared', 'browse_status', 'gone', 'current')
            if not have.get('deadline_iso') and want['deadline_iso']:
                event(slug, 'deadline_set', 'deadline_iso', None, want['deadline_iso'])

        # price history + price_change events
        prices = {f: want[f] for f in PRICE_FIELDS}
        prev = last_price.get(slug)
        if prev is None or any(not same(prev.get(f), prices[f]) for f in PRICE_FIELDS):
            if (slug, run_id) not in price_keys:
                create('price_history', typed('price_history', dict(prices, slug=slug, observed_at=run_at,
                                                                    run_id=run_id)))
            if prev is not None:
                for f in PRICE_FIELDS:
                    if not same(prev.get(f), prices[f]):
                        event(slug, 'price_change', f, prev.get(f), prices[f])

        # drill-down details
        wd = build_details(slug, d, snapshot['v6'].get(slug))
        hd = dets.get((slug,))
        if hd is None:
            create('deal_details', wd)
        else:
            update('deal_details', hd, changed_fields(hd, wd, ignore=('slug',)))

        # scores
        if slug in v7:
            ws = build_score(v7[slug], run_id, run_at)
            hs = latest_score.get(slug)
            if hs is not None and hs['score_sha'] == ws['score_sha']:
                update('scores', hs, {c: ws[c] for c in RANK_COLUMNS if not same(hs.get(c), ws[c])})
            elif (slug, run_id) not in score_keys:
                create('scores', ws)
                if hs is not None:
                    update('scores', hs, {'is_latest': False})
                    if not same(hs.get('v7_verdict'), ws['v7_verdict']):
                        event(slug, 'verdict_change', 'v7_verdict', hs.get('v7_verdict'), ws['v7_verdict'])
                    elif not same(hs.get('v7_score'), ws['v7_score']):
                        event(slug, 'score_change', 'v7_score', hs.get('v7_score'), ws['v7_score'])

    if trigger == 'investigate':
        event(only_slug, 'investigate_done', 'status', None, 'ok', note='re-scored')

    # owned tools stay untouched on a one-slug investigate
    if only_slug is None:
        owned = index(state, 'owned_tools')
        for row in build_owned(snapshot['capabilities']):
            have = owned.get((row['name'],))
            if have is None:
                create('owned_tools', row)
            else:
                # purchase_date / refund_by are filled by a human later; never overwrite them with null
                update('owned_tools', have, changed_fields(have, row, ignore=('name', 'purchase_date', 'refund_by')))

    # run row (create once; counts are those of the first sync of this run)
    if (run_id,) not in index(state, 'runs'):
        create('runs', build_run(snapshot, trigger, new_count, changed_count))
    return ops


def apply_plan(state, ops):
    """Apply a plan to an in-memory state (dry-run and tests). Returns the new state."""
    out = {t: [dict(r) for r in state.get(t, [])] for t in TABLES}
    next_id = {t: max([r.get('id') or 0 for r in out[t]] + [0]) + 1 for t in TABLES}
    for op in ops:
        t = op['table']
        if op['op'] == 'create':
            out[t].append(dict(op['fields'], id=next_id[t]))
            next_id[t] += 1
        else:
            for r in out[t]:
                if list(keyof(t, r)) == op['key'] and (op.get('id') is None or r.get('id') == op['id']):
                    r.update(op['fields'])
                    break
            else:
                raise ValueError(f'update target not found: {t} {op["key"]}')
    return out


def summarize(ops):
    s = {t: {'create': 0, 'update': 0} for t in TABLES}
    for op in ops:
        s[op['table']][op['op']] += 1
    return s


# ---------- NCB writer ----------
# The only origin this process may call. Instance id and secret come from the environment.
NCB_ORIGIN = 'https://api.nocodebackend.com'
NCB_HOST = 'api.nocodebackend.com'
READ_LIMIT = 500  # live NCB max page size (limit)
MAX_PAGES = 30  # cap so a hasMore loop cannot run away


def die(msg):
    print(msg, file=sys.stderr)
    raise SystemExit(2)


def writes_enabled():
    """Fail closed: missing, empty, or any value other than the exact string true."""
    return os.environ.get('APPSUMO_NCB_WRITE') == 'true'


def check_ncb_url(url):
    parts = urllib.parse.urlsplit(url)
    if (parts.scheme != 'https' or parts.hostname != NCB_HOST or parts.username or parts.password
            or parts.port not in (None, 443)):
        die('refusing NCB URL: host is not allowed')
    if not parts.path.startswith(('/read/', '/create/', '/update/')):
        die('refusing NCB URL: path is not allowed')
    return url


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    """Drop redirects so the Authorization header cannot leave the NCB host."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def _redact(text, secret, instance):
    text = scrub(text) or ''
    if secret:
        text = text.replace(secret, '[redacted]')
    if instance:
        text = text.replace(instance, '[redacted]')
    text = re.sub(r'Bearer\s+\S+', 'Bearer [redacted]', text)
    return text.replace('\n', ' ')[:240]


def _public_error(status, path, body, secret, instance):
    raw = body.decode('utf-8', 'replace') if isinstance(body, (bytes, bytearray)) else str(body or '')
    return f'NCB {path} failed: HTTP {status} {_redact(raw, secret, instance)}'.rstrip()


def _as_rows(payload, depth=0):
    if payload is None:
        return []
    if isinstance(payload, list):
        return payload
    if isinstance(payload, dict) and depth < 4:
        for key in ('data', 'records', 'rows', 'result'):
            if key in payload:
                return _as_rows(payload[key], depth + 1)
        if 'id' in payload:
            return [payload]
    die('NCB response was not a list of rows')


def _has_more(payload):
    """True only when the live read payload says another page exists."""
    if isinstance(payload, dict):
        meta = payload.get('metadata')
        if isinstance(meta, dict):
            return bool(meta.get('hasMore'))
    return False


def _normalize_remote_row(table, raw):
    """Map the stored route_score column back onto the schema. A legacy ROUTE key is accepted."""
    raw = dict(raw)
    if table == 'scores':
        if 'route_score' not in raw and 'ROUTE' in raw:
            raw['route_score'] = raw['ROUTE']
        raw.pop('ROUTE', None)
    return raw


def _wire_fields(table, fields):
    """Drop id and never send ROUTE. The numeric score is route_score on the wire."""
    out = {}
    for key, value in fields.items():
        if key == 'id':
            continue
        if table == 'scores' and key == 'ROUTE':
            out.setdefault('route_score', value)
            continue
        out[key] = value
    return out


def _row_from_remote(table, raw):
    if not isinstance(raw, dict) or raw.get('id') is None:
        die(f'NCB {table} row has no id')
    raw = _normalize_remote_row(table, raw)
    cols = SCHEMA[table]['columns']
    row = typed(table, {c: raw.get(c) for c in cols})
    try:
        row['id'] = int(raw['id'])
    except (TypeError, ValueError):
        die(f'NCB {table} row has a bad id')
    return row


def _egress(line):
    """Append a host-only line to EGRESS_LOG when that path is set. Never the query string."""
    path = os.environ.get('EGRESS_LOG')
    if not path:
        return
    try:
        with open(path, 'a', encoding='utf-8') as f:
            f.write(line.rstrip() + '\n')
    except OSError:
        pass


class NcbClient:
    """Read and upsert rows on https://api.nocodebackend.com. No other host."""

    def __init__(self, instance, secret, transport=None):
        if not instance or not secret:
            die('NCB_INSTANCE and NCB_SECRET_KEY are required')
        self.instance = instance
        self.secret = secret
        self.transport = transport or self._urllib

    @classmethod
    def from_env(cls, transport=None):
        return cls(os.environ.get('NCB_INSTANCE') or '', os.environ.get('NCB_SECRET_KEY') or '', transport)

    def _urllib(self, method, url, headers, data):
        # ProxyHandler({}) ignores http(s)_proxy so the key stays on this host.
        opener = urllib.request.build_opener(_NoRedirect, urllib.request.ProxyHandler({}))
        delay = 1
        for attempt in range(4):
            req = urllib.request.Request(url, data=data, headers=headers, method=method)
            try:
                with opener.open(req, timeout=60) as resp:
                    return resp.status, resp.read()
            except urllib.error.HTTPError as e:
                body = e.read()
                if e.code in (429, 500, 502, 503, 504) and attempt < 3:
                    time.sleep(delay)
                    delay *= 2
                    continue
                return e.code, body
            except urllib.error.URLError:
                if attempt < 3:
                    time.sleep(delay)
                    delay *= 2
                    continue
                die('NCB request failed: network error')
        die('NCB request failed: network error')

    def request(self, method, path, query=None, body=None):
        if not re.fullmatch(r'/(read|create)/[a-z_]+|/update/[a-z_]+/[0-9]+', path):
            die('refusing NCB URL: path is not allowed')
        q = {'Instance': self.instance}
        q.update(query or {})
        url = check_ncb_url(NCB_ORIGIN + path + '?' + urllib.parse.urlencode(q))
        payload = None if body is None else json.dumps(body, ensure_ascii=False, separators=(',', ':')).encode('utf-8')
        headers = {
            'Authorization': 'Bearer ' + self.secret,
            'Accept': 'application/json',
            'Content-Type': 'application/json',
            'User-Agent': 'appsumo-watch-ncb-sync',
        }
        _egress(f'ALLOW ncb {method} {path}')
        status, raw = self.transport(method, url, headers, payload)
        if status < 200 or status >= 300:
            die(_public_error(status, path, raw, self.secret, self.instance))
        if not raw:
            return None
        try:
            return json.loads(raw.decode('utf-8'))
        except ValueError:
            die(_public_error(status, path, b'invalid json', self.secret, self.instance))

    def read_table(self, table):
        if table not in SCHEMA:
            die('unknown table')
        rows, page, seen = [], 1, set()
        while page <= MAX_PAGES:
            payload = self.request('GET', f'/read/{table}', {'limit': READ_LIMIT, 'page': page})
            batch = _as_rows(payload)
            fresh = []
            for raw in batch:
                if not isinstance(raw, dict):
                    die(f'NCB {table} row was not an object')
                ident = raw.get('id')
                if ident in seen:
                    continue
                seen.add(ident)
                fresh.append(raw)
            if batch and not fresh:
                die(f'NCB pagination for {table} repeated a page')
            rows.extend(_row_from_remote(table, raw) for raw in fresh)
            if not batch or not _has_more(payload):
                return rows
            page += 1
        die(f'NCB pagination for {table} ran too long')

    def read_state(self):
        return {t: self.read_table(t) for t in TABLES}

    def apply(self, ops):
        for op in ops:
            table, fields = op['table'], _wire_fields(op['table'], op['fields'])
            if op['op'] == 'create':
                self.request('POST', f'/create/{table}', body=fields)
            elif op['op'] == 'update':
                ident = op.get('id')
                if isinstance(ident, bool) or not isinstance(ident, int) or ident < 1:
                    die(f'update {table} has no NCB id')
                if fields:
                    self.request('PUT', f'/update/{table}/{ident}', body=fields)
            else:
                die('unknown op')


def record_investigate_failed(slug, run_id, note):
    """Insert one investigate_failed event. No-op unless APPSUMO_NCB_WRITE is exactly true."""
    if not writes_enabled():
        print('NCB writes are off. APPSUMO_NCB_WRITE must be exactly true.', file=sys.stderr)
        return 0
    if not slug or not SLUG_RE.fullmatch(slug):
        print('invalid slug', file=sys.stderr)
        return 2
    if not run_id or not re.fullmatch(r'[A-Za-z0-9._-]{1,80}', run_id):
        print('invalid run id', file=sys.stderr)
        return 2
    text = (scrub(note) or 'fetch or score failed')[:240]
    now = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    row = typed('events', {
        'slug': slug, 'at': now, 'kind': 'investigate_failed', 'field': 'status',
        'old_value': None, 'new_value': 'failed', 'run_id': run_id, 'note': text,
    })
    client = NcbClient.from_env()
    client.request('POST', '/create/events', body=row)
    print('recorded investigate_failed')
    return 0


def _summary(snap, trigger, dry_run, ops):
    return {'run_id': snap['run_id'], 'trigger': trigger, 'run_trigger': trigger, 'dry_run': dry_run,
            'ops': len(ops), 'tables': summarize(ops)}


def _main(argv):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--data-dir')
    ap.add_argument('--dry-run', action='store_true')
    ap.add_argument('--state', help='current table contents as JSON (dry-run only; default empty)')
    ap.add_argument('--write-state', help='write the state after applying the plan (dry-run only)')
    ap.add_argument('--plan-out', help='write the full plan as JSON')
    ap.add_argument('--run-id')
    ap.add_argument('--trigger', default='schedule', choices=TRIGGERS)
    ap.add_argument('--only-slug', default='')
    ap.add_argument('--record-event', choices=['investigate_failed'], default='')
    ap.add_argument('--note', default='')
    a = ap.parse_args(argv)
    only = a.only_slug or None
    if a.record_event:
        return record_investigate_failed(only, a.run_id or '', a.note)
    if not a.data_dir:
        print('--data-dir is required', file=sys.stderr)
        return 2
    snap = load_snapshot(a.data_dir, a.run_id, a.trigger)
    if a.dry_run:
        state = read_json(a.state, {}) if a.state else {}
        ops = plan_sync(state, snap, a.trigger, only)
        if a.plan_out:
            with open(a.plan_out, 'w', encoding='utf-8') as f:
                json.dump(ops, f, indent=1, sort_keys=True)
        if a.write_state:
            with open(a.write_state, 'w', encoding='utf-8') as f:
                json.dump(apply_plan(state, ops), f, indent=1, sort_keys=True)
        print(json.dumps(_summary(snap, a.trigger, True, ops), indent=1))
        return 0
    if not writes_enabled():
        print('NCB writes are off. APPSUMO_NCB_WRITE must be exactly true. Use --dry-run.', file=sys.stderr)
        return 2
    if a.state or a.write_state:
        print('--state and --write-state are dry-run only.', file=sys.stderr)
        return 2
    client = NcbClient.from_env()
    state = client.read_state()
    ops = plan_sync(state, snap, a.trigger, only)
    if a.plan_out:
        with open(a.plan_out, 'w', encoding='utf-8') as f:
            json.dump(ops, f, indent=1, sort_keys=True)
    client.apply(ops)
    print(json.dumps(_summary(snap, a.trigger, False, ops), indent=1))
    return 0


def main(argv=None):
    try:
        return _main(argv)
    except SystemExit as e:
        if e.code == 2:
            return 2
        raise


if __name__ == '__main__':
    sys.exit(main())
