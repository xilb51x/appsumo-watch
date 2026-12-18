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

# Dec 17 2026 (James, card t1183s4825): stop saving the old v7 scores rows. The `scores` table gets no
# create/update from this sync any more. Dec 18 2026: while this stays False, core_tables() also omits
# `scores`, so a daily run never reads that table (safe to archive and clear). v7 scoring itself still
# runs and still feeds deals/deal_details. Set True to resume v7 score history and the scores read.
# scores_v8 (current scoring) is unaffected by this flag.
WRITE_V7_SCORES = False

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
            'source': T, 'vendor_url': T, 'raw_sha256': T, 'tagline': T, 'overview': T},
    },
    'deal_details': {
        'key': ('slug',),
        'columns': {
            'slug': T, 'top_reviews_json': T, 'reviews_summary': T, 'qa_red_flags_json': T, 'faq_count': I,
            'v6_why': T, 'v6_missing_piece': T, 'v6_argue_against': T, 'v6_refund_or_cancel': T,
            'v6_first_scored': T, 'v6_last_scored': T, 'qa_answers_json': T},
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
                        license_status=T, purchase_date=D, refund_by=D),
    },
    'runs': {
        'key': ('run_id',),
        # run_trigger: NCB rejected the column name "trigger" (MySQL reserved word).
        'columns': {'run_id': T, 'workflow': T, 'run_trigger': T, 'started_at': D, 'finished_at': D, 'ok': B,
                    'new_count': I, 'changed_count': I, 'rc_json': T, 'artifact_url': T},
    },
}

# ---------- v8.1 shadow scores (Dec 1 2026, James approved t75s328) ----------
# scores_v8 was created in the NCB UI from pipeline/schema/ncb-scores-v8-PROPOSED.md (43 columns + id).
# NCB lowercases names, so the v8 lens columns are lowercase and ROUTE is route_score.
V8_MODEL = 'v8.1'
V8_CSV_MAP = [  # (NCB column, CSV column)
    ('slug', 'slug'), ('run_id', None), ('name', 'name'), ('v8_verdict', 'v8_verdict'), ('v8_score', 'v8_score'),
    ('confidence', 'confidence'), ('why', 'why'), ('primary_function', 'primary_function'), ('tag_source', 'tag_source'),
    ('functions', 'functions'), ('owned_overlap_primary', 'owned_overlap_primary'), ('potential_streams', 'potential_streams'),
    ('top_stream', None), ('opportunity', 'opportunity'), ('rtm_fit', 'rtm_fit'), ('runtime_model', 'runtime_model'),
    ('credit_model', 'credit_model'), ('delayed_unlock', None), ('entry_tier', 'entry_tier'),
    ('best_value_tier', 'best_value_tier'), ('minimum_viable_tier', 'minimum_viable_tier'),
    ('best_own_use_tier', 'best_own_use_tier'), ('best_resale_tier', 'best_resale_tier'), ('resale_signal', 'resale_signal'),
    ('h90', 'H90'), ('h12', 'H12'), ('h36', 'H36'), ('route_score', 'ROUTE'), ('gap', 'GAP'), ('potential', 'POTENTIAL'),
    ('produce', 'PRODUCE'), ('passive', 'PASSIVE'), ('econ', 'ECON'), ('proof', 'PROOF'), ('risk', 'RISK'),
    ('breadth', 'BREADTH'), ('reviews', 'reviews'), ('rating', 'rating'), ('deadline_et', 'deadline_et'),
    ('scored_at', None), ('model', None), ('is_latest', None), ('score_sha', None)]
V8_NUM = {'v8_score', 'h90', 'h12', 'h36', 'route_score', 'gap', 'potential', 'produce', 'passive', 'econ', 'proof',
          'risk', 'breadth', 'rating'}
V8_BOOL = {'rtm_fit', 'delayed_unlock', 'is_latest'}
V8_BOOK = ('run_id', 'scored_at', 'model', 'is_latest', 'score_sha')  # not part of score_sha
SCHEMA['scores_v8'] = {
    'key': ('slug', 'run_id'),
    'columns': {c: (N if c in V8_NUM else I if c == 'reviews' else B if c in V8_BOOL else D if c == 'scored_at' else T)
                for c, _ in V8_CSV_MAP},
}
V8_TABLE = 'scores_v8'
TEXT_MAX_BYTES = 60000  # under MySQL TEXT (65,535 bytes)
V8_TRUNCATE_STEPS = (255, 100, 50)  # retry lengths when NCB rejects a row (VARCHAR limits unknown here)
# Known short VARCHARs in the scores_v8 table as created in the NCB UI (Dec 1 backfill: deadline_et
# rejects values over 64 chars and accepts 50). Clipped before the write; score_sha uses the full text.
V8_LIMITS = {'slug': 80, 'run_id': 40, 'v8_verdict': 10, 'deadline_et': 50}
V8_SPOT = ('local-rank-tracker', 'wpautoblogcom', 'rival-ads', 'zerowork', 'markupgo')

# ---------- v8.2 API lens columns (James Dec 2 2026; SPEC-v8.2-api-and-detail-cleanup.md section 6) ----------
# Additive, nullable NCB columns. NCB has no schema API, so they are added in the NCB UI first; until
# then repo var APPSUMO_NCB_V8_API stays unset and this table keeps its exact v8.1 shape (same score_sha,
# no rewrites). A v8.2 CSV is never written without them (plan_v8 refuses), so the dashboard never
# sees a v8.2 row that lacks its API fields. api_status has five values and never 'unknown'.
V8_API_MAP = [('api_status', 'api_status'), ('api_score', 'api_score'), ('api_score_100', 'api_score_100'),
              ('api_unlock_tier', 'api_unlock_tier'), ('api_tier_price', 'api_tier_price'), ('api_note', 'api_note'),
              ('api_source', 'api_source'), ('api_verified_at', 'api_verified_at'), ('api_ltd_access', 'api_ltd_access'),
              ('api_basis', 'api_basis'), ('api_verify_state', 'api_verify_state'), ('route_gate', 'route_gate'),
              ('verdict_pre_owned', 'verdict_pre_owned'), ('scoring_version', 'scoring_version')]
V8_API_NUM = {'api_score', 'api_tier_price', 'route_gate'}
V8_API_INT = {'api_score_100'}
V8_API_LIMITS = {'api_status': 16, 'api_unlock_tier': 80, 'api_note': 255, 'api_source': 300, 'api_verified_at': 10,
                 'api_ltd_access': 12, 'api_basis': 40, 'api_verify_state': 8, 'verdict_pre_owned': 12, 'scoring_version': 8}
API_STATUSES = ('api_and_mcp', 'api', 'mcp', 'webhook_only', 'no_api')


def v8_api_enabled():
    """Fail closed: only the exact string true (set after the NCB UI columns exist)."""
    return os.environ.get('APPSUMO_NCB_V8_API') == 'true'


def enable_v8_api(on=True):
    """Add (or remove) the v8.2 API columns on SCHEMA['scores_v8']. Idempotent."""
    cols = SCHEMA['scores_v8']['columns']
    for c, _ in V8_API_MAP:
        if on:
            cols[c] = N if c in V8_API_NUM else I if c in V8_API_INT else T
        else:
            cols.pop(c, None)
    for c, n in V8_API_LIMITS.items():
        if on:
            V8_LIMITS[c] = n
        else:
            V8_LIMITS.pop(c, None)


# ---------- v8.2 cost / plan-lock / overlap gate columns (James Dec 4 2026; SPEC-v8.2-cost-lock-gates.md) ----------
# Additive, nullable NCB columns (pipeline/schema/ncb-scores-v8-2-gate-columns.md). NCB has no schema API, so
# they are added in the NCB UI first. Until then repo var APPSUMO_NCB_V8_GATES stays unset and scores_v8 keeps its
# exact v8.2 shape (same score_sha, no rewrites). The verdict cap and the plain-English gate reasons already
# reach NCB through v8_verdict and why, so the columns only add queryable detail.
V8_GATE_MAP = [(c, c) for c in ('ai_key_requirement', 'ai_key_providers', 'ai_key_note', 'ai_key_source',
                                'feature_plan_lock', 'feature_plan_lock_quote', 'overlap_level', 'overlap_tools',
                                'gate_status', 'gate_cap', 'gate_reasons', 'gate_flags')]
V8_GATE_LIMITS = {'ai_key_requirement': 16, 'ai_key_providers': 80, 'ai_key_note': 255, 'ai_key_source': 300,
                  'feature_plan_lock': 255, 'feature_plan_lock_quote': 400, 'overlap_level': 8, 'overlap_tools': 255,
                  'gate_status': 10, 'gate_cap': 8, 'gate_reasons': 500, 'gate_flags': 500}


def v8_gates_enabled():
    """Fail closed: only the exact string true (set after the NCB UI columns exist)."""
    return os.environ.get('APPSUMO_NCB_V8_GATES') == 'true'


def enable_v8_gates(on=True):
    """Add (or remove) the v8.2 gate columns on SCHEMA['scores_v8']. Idempotent."""
    cols = SCHEMA['scores_v8']['columns']
    for c, _ in V8_GATE_MAP:
        if on:
            cols[c] = T
        else:
            cols.pop(c, None)
    for c, n in V8_GATE_LIMITS.items():
        if on:
            V8_LIMITS[c] = n
        else:
            V8_LIMITS.pop(c, None)


def csv_is_v82(rows):
    return any((r.get('scoring_version') or '').strip() == 'v8.2' for r in rows or [])


if v8_api_enabled():
    enable_v8_api(True)
if v8_gates_enabled():
    enable_v8_gates(True)
TABLES = list(SCHEMA)


def core_tables():
    """Tables the core sync reads from NCB. scores_v8 is a later phase.

    `scores` is included only while WRITE_V7_SCORES is true. With the flag false the daily run
    never pages that table, so the legacy v7 rows can be archived without slowing the sync.
    Call this at read time: tests flip WRITE_V7_SCORES after import.
    """
    return [t for t in TABLES if t != V8_TABLE and (WRITE_V7_SCORES or t != 'scores')]


# Default at import (WRITE_V7_SCORES is false). Live reads call core_tables() so a flipped flag is honored.
CORE_TABLES = core_tables()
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
        'qa': (read_json(os.path.join(data_dir, 'appsumo', 'deal-db', 'qa-watch.json'), {}) or {}).get('deals') or {},
        'v7': read_csv(os.path.join(data_dir, 'appsumo', 'reports', 'v7-master-scores.csv')),
        'v8': read_csv(os.path.join(data_dir, 'appsumo', 'reports', 'v8-master-scores.csv')),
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
        'tagline': deal_tagline(seen, detail),
        'overview': deal_overview(detail),
    }
    return typed('deals', row)


TAGLINE_MAX = 300
OVERVIEW_MAX = 500


def deal_overview(detail):
    """Opening of AppSumo's product overview for the card's second line (same cut as build_product_facts)."""
    for raw in (detail.get('overview_text'), detail.get('story_text')):
        if isinstance(raw, str):
            text = re.sub(r'\s+', ' ', raw).strip()
            text = re.split(r'\bTL;DR\b', text, maxsplit=1, flags=re.I)[0].strip()
            if text:
                return scrub(text[:OVERVIEW_MAX].rstrip())
    return None


def deal_tagline(seen, detail):
    """AppSumo's own one-line card description: listing first, then the product page."""
    for raw in (seen.get('card_description'), detail.get('card_description')):
        if isinstance(raw, str):
            text = re.sub(r'\s+', ' ', raw).strip()
            if text:
                return scrub(text[:TAGLINE_MAX].rstrip())
    return None


QA_ANSWERS_MAX = 6000


def qa_answers_json(qa):
    """Founder answers (and still-waiting questions) about API/credits from qa-watch.json, scrubbed."""
    if not isinstance(qa, dict):
        return None
    keep = lambda items, n: [scrub_tree({k: i.get(k) for k in ('created', 'title', 'question', 'answer', 'topic') if k in i})
                             for i in (items or [])[:n] if isinstance(i, dict)]
    body = {'checked': qa.get('checked'), 'answered': keep(qa.get('answered'), 5), 'waiting': keep(qa.get('waiting'), 3)}
    if not body['answered'] and not body['waiting']:
        return None
    text = canon(body)
    while len(text.encode('utf-8')) > QA_ANSWERS_MAX and (body['waiting'] or body['answered']):
        (body['waiting'] or body['answered']).pop()
        text = canon(body)
    return text


def build_details(slug, detail, v6row, qa=None):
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
        'qa_answers_json': qa_answers_json(qa),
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


def clip_bytes(text, limit):
    """Cut text to at most limit UTF-8 bytes without splitting a character."""
    if text is None:
        return None
    b = text.encode('utf-8')
    return text if len(b) <= limit else b[:limit].decode('utf-8', 'ignore')


def build_score_v8(v8row, run_id, scored_at):
    row = {}
    api_on = 'api_status' in SCHEMA[V8_TABLE]['columns']
    gates_on = 'gate_status' in SCHEMA[V8_TABLE]['columns']
    for col, src in V8_CSV_MAP + (V8_API_MAP if api_on else []) + (V8_GATE_MAP if gates_on else []):
        if src is not None:
            v = v8row.get(src)
            row[col] = None if v in (None, '') else v
    model = (v8row.get('scoring_version') or '').strip() or V8_MODEL
    if api_on:
        if row.get('api_status') not in (None,) + API_STATUSES:
            raise ValueError(f"scores_v8 {v8row.get('slug')}: api_status {row.get('api_status')!r} is not one of {API_STATUSES}")
        if row.get('api_verified_at'):
            row['api_verified_at'] = str(row['api_verified_at'])[:10]
        if row.get('api_verify_state') != 'verified':
            row['api_verify_state'] = 'pending'
            for c in ('api_status', 'api_score', 'api_score_100'):
                row[c] = None
    streams = row.get('potential_streams') or ''
    row['top_stream'] = streams.split(' | ')[0].split(' ')[0] if streams.strip() else None
    row['delayed_unlock'] = 'delayed_unlock' in (row.get('credit_model') or '')
    for col, kind in SCHEMA[V8_TABLE]['columns'].items():
        if kind == T and isinstance(row.get(col), str):
            row[col] = clip_bytes(scrub(row[col]), TEXT_MAX_BYTES)
    row = typed(V8_TABLE, dict(row, run_id=run_id, scored_at=scored_at, model=model, is_latest=True))
    row['score_sha'] = score_sha_v8(row)
    for col, limit in V8_LIMITS.items():
        if isinstance(row.get(col), str) and len(row[col]) > limit:
            row[col] = row[col][:limit]
    return row


def v8_repairs(stored, wanted):
    """Text columns the store holds as a strict prefix of the wanted value (cut by an earlier
    fallback). Only prefixes count, so NCB-side normalization can never cause daily rewrites."""
    out = {}
    for col, kind in SCHEMA[V8_TABLE]['columns'].items():
        a, b = stored.get(col), wanted.get(col)
        if kind == T and col not in ('slug', 'run_id', 'score_sha') and isinstance(a, str) and isinstance(b, str) \
                and len(a) < len(b) and b.startswith(a):
            out[col] = b
    return out


def score_sha_v8(row):
    body = {c: row.get(c) for c in SCHEMA[V8_TABLE]['columns'] if c not in V8_BOOK}
    return sha256_bytes(canon(body).encode())[:16]


def _ncb_id(row):
    """Positive integer id from a live NCB row or a dry-run state row. None when there is nothing to PUT."""
    ident = None if not row else row.get('id')
    if isinstance(ident, bool) or not isinstance(ident, int) or ident < 1:
        return None
    return ident


def plan_v8(state, snapshot):
    """scores_v8 ops: one current row per slug.

    When the slug already has an is_latest row with an id and score_sha changed, that row is updated
    in place (changed columns, including run_id, scored_at and score_sha; is_latest stays true).
    An unchanged score_sha is a no-op, or a v8_repairs update when stored text is a strict prefix
    of the wanted value. A slug with no latest row is created. A latest row with no id cannot be
    updated in NCB, so that case still appends a row and clears is_latest on the old one.
    If the new (slug, run_id) is already stored on a different row, the current run_id is kept so
    the natural key stays unique.
    """
    run_id = snapshot['run_id']
    run_at = to_utc((snapshot['manifest'] or {}).get('ended_et')) or to_utc(
        (snapshot['manifest'] or {}).get('started_et'))
    if not run_at:
        raise SystemExit(f'run {run_id}: manifest has no started_et/ended_et')
    if csv_is_v82(snapshot.get('v8')) and 'api_status' not in SCHEMA[V8_TABLE]['columns']:
        raise SystemExit('scores_v8: the CSV is v8.2 but APPSUMO_NCB_V8_API is not true (add the NCB UI columns first)')
    rows = state.get(V8_TABLE, [])
    latest = {r['slug']: r for r in rows if r.get('is_latest')}
    keys = set(index(state, V8_TABLE))
    ops, done = [], set()
    for src in snapshot.get('v8') or []:
        slug = src.get('slug') or ''
        if not SLUG_RE.fullmatch(slug) or slug in done:
            continue
        done.add(slug)
        ws = build_score_v8(src, run_id, run_at)
        hs = latest.get(slug)
        ident = _ncb_id(hs)
        if hs is not None and hs.get('score_sha') == ws['score_sha']:
            fix = v8_repairs(hs, ws)
            if fix and ident is not None:
                ops.append({'op': 'update', 'table': V8_TABLE, 'key': list(keyof(V8_TABLE, hs)), 'id': ident,
                            'fields': fix, 'repair': True})
            continue
        if ident is not None:
            wanted = ws
            old_key = keyof(V8_TABLE, hs)
            new_key = (slug, run_id)
            if new_key != old_key and new_key in keys:
                wanted = dict(ws, run_id=hs.get('run_id'))
            fields = changed_fields(hs, wanted)
            fields.pop('is_latest', None)
            fields['is_latest'] = True
            ops.append({'op': 'update', 'table': V8_TABLE, 'key': list(old_key), 'id': ident, 'fields': fields})
            continue
        if (slug, run_id) in keys:
            continue
        ops.append({'op': 'create', 'table': V8_TABLE, 'key': [slug, run_id], 'fields': ws})
        if hs is not None:
            ops.append({'op': 'update', 'table': V8_TABLE, 'key': list(keyof(V8_TABLE, hs)), 'id': hs.get('id'),
                        'fields': {'is_latest': False}, 'after_create_of': slug})
    return ops


def v8_writes_enabled():
    """Fail closed, like APPSUMO_NCB_WRITE: only the exact string true."""
    return os.environ.get('APPSUMO_NCB_V8_WRITE') == 'true'


def truncated(fields, limit, only=None):
    """Cut string columns to limit chars: only the named column when NCB said which one, else all."""
    out = dict(fields)
    for col, kind in SCHEMA[V8_TABLE]['columns'].items():
        if only is not None and col != only:
            continue
        if kind == T and col not in ('slug', 'run_id') and isinstance(out.get(col), str) and len(out[col]) > limit:
            out[col] = out[col][:limit]
    return out


def rejected_column(err):
    """MySQL 'Data too long for column 'x'' names the column; return it when it is a scores_v8 column."""
    m = re.search(r"column\W+([a-z0-9_]+)", err or '', re.I)
    col = m.group(1).lower() if m else None
    return col if col in SCHEMA[V8_TABLE]['columns'] else None


def soft_write(send, fields):
    """send(fields) -> (ok, status, err). Retry a rejected write with the named column cut, then with
    every string cut, through V8_TRUNCATE_STEPS. Returns (ok, err, cut)."""
    ok, _, err = send(fields)
    if ok:
        return True, None, False
    col = rejected_column(err)
    tries = [(n, col) for n in V8_TRUNCATE_STEPS + (40, 20)] if col else []
    tries += [(n, None) for n in V8_TRUNCATE_STEPS]
    for limit, only in tries:
        ok, _, err2 = send(truncated(fields, limit, only))
        if ok:
            return True, None, True
        err = err2 or err
    return False, err, False


# capabilities.csv `codes` holds a summary such as "2 total; 1 redeemed, 1 expired" or "4 stacked"
# (Dec 2026), not raw codes. Read the stated total and the license states; only the fixed state words
# below are ever stored, so a raw code value can never reach NCB. Anything else falls back to counting
# the separated entries, as before.
CODES_TOTAL_RE = re.compile(r'^\s*(\d{1,3})\s*(?:total|stacked|codes?)?\s*(?:[;,(]|$)', re.I)
LICENSE_STATES = ('activated', 'redeemed', 'expired', 'inactive', 'refunded')
LICENSE_STATE_RE = re.compile(r'(?:(\d{1,3})\s+)?\b(' + '|'.join(LICENSE_STATES) + r')\b', re.I)


def parse_codes(codes):
    """Return (codes_count, license_status) from a capabilities.csv `codes` cell. Values never leave."""
    text = (codes or '').strip()
    if not text:
        return None, None
    states = []
    for n, word in LICENSE_STATE_RE.findall(text):
        word = word.lower()
        states.append(f'{n} {word}' if n else word)
    status = ', '.join(states) or None
    m = CODES_TOTAL_RE.match(text)
    if m:
        return int(m.group(1)), status
    if status or text.lower().startswith('unverified'):
        return None, status
    return len([c for c in re.split(r'[;,|\n]+', text) if c.strip()]), None


def build_owned(path):
    rows = []
    for src in read_csv(path):
        out = {c: (scrub(src.get(c)) or None) for c in OWNED_ALLOWED}
        if not out['name']:
            continue
        codes = src.get('codes') or ''  # counted, never stored or printed
        out['codes_count'], out['license_status'] = parse_codes(codes)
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
        wd = build_details(slug, d, snapshot['v6'].get(slug), (snapshot.get('qa') or {}).get(slug))
        hd = dets.get((slug,))
        if hd is None:
            create('deal_details', wd)
        else:
            update('deal_details', hd, changed_fields(hd, wd, ignore=('slug',)))

        # scores (v7 history; off since Dec 17 2026, see WRITE_V7_SCORES)
        if WRITE_V7_SCORES and slug in v7:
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
MAX_PAGES = 100  # 50,000 rows a table; scores passed 15,000 on Dec 15 2026 and stopped the sync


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
        ok, status, data = self.try_request(method, path, query, body)
        if not ok:
            die(data)
        return data

    def try_request(self, method, path, query=None, body=None):
        """Like request, but an HTTP error returns (False, status, redacted message) instead of exiting."""
        if not re.fullmatch(r'/(read|create)/[a-z0-9_]+|/update/[a-z0-9_]+/[0-9]+', path):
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
            return False, status, _public_error(status, path, raw, self.secret, self.instance)
        if not raw:
            return True, status, None
        try:
            return True, status, json.loads(raw.decode('utf-8'))
        except ValueError:
            return False, status, _public_error(status, path, b'invalid json', self.secret, self.instance)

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

    def read_state(self, tables=None):
        return {t: self.read_table(t) for t in (tables or TABLES)}

    def apply_tolerant(self, ops, max_consecutive_fail=10):
        """scores_v8 writer: never stops mid-batch on one bad row. A rejected create is retried with string
        columns cut to 255, 100, then 50 characters; a row that still fails is counted and skipped, and the
        is_latest flip of its previous row is skipped too. Ten failed rows in a row stop the phase (systematic
        error such as a missing column), which is reported, not hidden."""
        res = {'create': 0, 'update': 0, 'repaired': 0, 'truncated': 0, 'failed': 0, 'errors': [], 'stopped': False}
        failed_slugs, streak = set(), 0
        for op in ops:
            table, fields = op['table'], _wire_fields(op['table'], op['fields'])
            if op['op'] == 'create':
                ok, err, cut = soft_write(lambda f: self.try_request('POST', f'/create/{table}', body=f), fields)
                if ok:
                    res['create'] += 1
                    res['truncated'] += int(cut)
                    streak = 0
                else:
                    res['failed'] += 1
                    failed_slugs.add(op['key'][0])
                    if len(res['errors']) < 3 and err not in res['errors']:
                        res['errors'].append(err)
                    streak += 1
                    if streak >= max_consecutive_fail:
                        res['stopped'] = True
                        break
            elif op['op'] == 'update':
                if op.get('after_create_of') in failed_slugs:
                    continue
                ident = op.get('id')
                if isinstance(ident, bool) or not isinstance(ident, int) or ident < 1:
                    res['failed'] += 1
                    continue
                ok, err, cut = soft_write(lambda f: self.try_request('PUT', f'/update/{table}/{ident}', body=f), fields)
                if ok:
                    res['update'] += 1
                    res['truncated'] += int(cut)
                    res['repaired'] += int(bool(op.get('repair')))
                else:
                    res['failed'] += 1
                    if len(res['errors']) < 3 and err not in res['errors']:
                        res['errors'].append(err)
        return res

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


def verify_v8(rows):
    """Counts and spot rows from a fresh scores_v8 read. Public deal facts only."""
    latest = [r for r in rows if r.get('is_latest')]
    spot = {}
    for r in latest:
        if r.get('slug') in V8_SPOT:
            spot[r['slug']] = {k: r.get(k) for k in ('v8_verdict', 'v8_score', 'runtime_model', 'credit_model',
                                                       'delayed_unlock', 'best_own_use_tier', 'best_resale_tier',
                                                       'top_stream', 'opportunity', 'run_id')}
    verdicts = {}
    for r in latest:
        verdicts[r.get('v8_verdict')] = verdicts.get(r.get('v8_verdict'), 0) + 1
    out = {'rows_total': len(rows), 'is_latest_rows': len(latest),
           'is_latest_distinct_slugs': len({r.get('slug') for r in latest}),
           'verdicts_latest': dict(sorted(verdicts.items(), key=lambda kv: str(kv[0]))), 'spot': spot}
    if 'api_status' in SCHEMA[V8_TABLE]['columns']:
        api, state, models = {}, {}, {}
        for r in latest:
            api[str(r.get('api_status'))] = api.get(str(r.get('api_status')), 0) + 1
            state[str(r.get('api_verify_state'))] = state.get(str(r.get('api_verify_state')), 0) + 1
            models[str(r.get('model'))] = models.get(str(r.get('model')), 0) + 1
        out.update(api_status_latest=dict(sorted(api.items())), api_verify_state_latest=dict(sorted(state.items())),
                   model_latest=dict(sorted(models.items())),
                   unknown_latest=sum(1 for r in latest if str(r.get('api_status') or '').lower() == 'unknown'))
    return out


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


def _v8_planned(trigger, only):
    """scores_v8 follows full-catalog syncs only (an investigate run re-scores v7 for one slug)."""
    return only is None and trigger != 'investigate'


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
        if _v8_planned(a.trigger, only):
            ops += plan_v8(state, snap)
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
    state = client.read_state(core_tables())
    ops = plan_sync(state, snap, a.trigger, only)
    if a.plan_out:
        with open(a.plan_out, 'w', encoding='utf-8') as f:
            json.dump(ops, f, indent=1, sort_keys=True)
    client.apply(ops)
    print(json.dumps(_summary(snap, a.trigger, False, ops), indent=1))
    # v8.1 phase: after the core sync, never able to undo it. Off unless APPSUMO_NCB_V8_WRITE is exactly true.
    if not _v8_planned(a.trigger, only):
        return 0
    if not v8_writes_enabled():
        print('scores_v8 skipped (APPSUMO_NCB_V8_WRITE is not true)', file=sys.stderr)
        return 0
    if not snap.get('v8'):
        print('scores_v8 skipped (no reports/v8-master-scores.csv in the snapshot)', file=sys.stderr)
        return 0
    if csv_is_v82(snap['v8']) and not v8_api_enabled():
        print('scores_v8 skipped (v8.2 CSV needs APPSUMO_NCB_V8_API=true after the NCB UI columns exist)', file=sys.stderr)
        return 0
    v8_state = {V8_TABLE: client.read_table(V8_TABLE)}
    v8_ops = plan_v8(v8_state, snap)
    res = client.apply_tolerant(v8_ops)
    check = verify_v8(client.read_table(V8_TABLE))
    print(json.dumps({'scores_v8': {'planned': len(v8_ops), 'csv_rows': len(snap['v8']), **res, 'verify': check}},
                     indent=1, default=str), file=sys.stderr)
    if res['failed'] or res['stopped']:
        print('scores_v8: some rows failed; the core sync above is unaffected', file=sys.stderr)
        return 3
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
