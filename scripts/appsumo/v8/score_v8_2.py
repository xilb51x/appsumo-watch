"""score_v8.py - v8 PROPOSAL scorer. Plain Python, deterministic, NO AI/model calls. Read-only on v7/v6 files and capabilities.csv.
Run:  python3 /workspace/appsumo/v8/score_v8.py            -> cart backtest (23 live Dec 1 pulls) + Nov 30 catalog re-score
Writes only under /workspace/appsumo/v8/: backtest-cart-2026-12-01.csv, catalog-v8-2026-11-30.csv, BACKTEST.md
Never opens *product-list*.csv or .secrets.
"""
import csv, glob, hashlib, json, math, os, re, sys, datetime as dt, collections as C
sys.path.insert(0, os.path.dirname(__file__))
from taxonomy_v8 import GROUP_LABEL, STRONG_RESALE_KEY, WEAK_RESALE_KEY, UNLIMITED_CLIENT_KEY, SELF_SERVE_TEXT, OPS_FIT, FUNC, STREAMS, ENABLER, ASSET, OWNED_FUNC_ADD, OWNED_FUNC_DROP, INACTIVE_RX, INACTIVE_USEFULNESS, POOL2FUNC, OWNED_EXTRA
from overrides_v8 import OVR, MISTAG
# Dec 3 2026 (James t92u/t93u): no 'Verify' verdict, ever. verify_deal.auto_verify() is the deterministic verification step for regex-tagged Buy/Test rows.
from verify_deal import auto_verify, summary as verify_summary
# v8.2: API lens. api_scoring_v8_2 (pure) is the single source of truth for the enum + score_api(); verified overrides + the verify_api.py cache feed api_eval().
from api_scoring_v8_2 import STATUSES as API_STATUSES, BASE as API_BASE, LABEL as API_LABEL, PRICE_FACTOR, score_api, status_of, load_cache
from overrides_api_v8_2 import API_OVR
# v8.2 cost/lock gates (James Dec 4 2026, after the Structura refund): AI-key cost, feature plan lock and owned-tool overlap are HARD gates for Buy/Test.
import cost_lock_gates as G
from overrides_gates_v8_2 import GATE_OVR
# v8.1 integration (CTO, Dec 1 2026): paths are env-overridable so the GitHub Actions shadow job can run this file
# unmodified. Defaults keep the original box layout.
A = os.environ.get('APPSUMO_ROOT', '/workspace/appsumo'); DB = f'{A}/deal-db'
CART = os.environ.get('APPSUMO_V8_CART_DIR', f'{A}/cart-audit-2026-12-01'); OUTD = os.environ.get('APPSUMO_V8_OUT', f'{A}/v8')
V7 = os.environ.get('APPSUMO_V7_CSV', f'{A}/reports/v7-proposal-2026-11-30.csv')
CATALOG_OUT = os.environ.get('APPSUMO_V8_CATALOG_OUT', f'{OUTD}/catalog-v8.2-2026-11-30.csv')
CATALOG_DATE = dt.date.fromisoformat(os.environ.get('APPSUMO_V8_DATE', '2026-11-30'))
# James t878u (Nov 30 2026): "no dont skip those i want to see them all". runtime_model is a LABEL ONLY:
# it never changes a lens, the score or the verdict. The original v8 runtime penalties are kept below behind
# this flag (superseded, not deleted).
RUNTIME_LABEL_ONLY = True
NON_CLOUD = ('local_only', 'browser_extension')
BUY, WATCH, PRIOR, PER_FUNC = 70, 50, 4.56, 3
VERSION = 'v8.2'
# v8.2 weights (recalibrated Dec 3 2026, James: API 15% -> 8%). total = .25 H90 + .40 H12 + .35 H36. Flat weights (sum 100):
#   API 8.0 | POTENTIAL 23.3 | PROOF 16.0 | GAP 12.7 | ECON 12.25 | PRODUCE 11.2 | PASSIVE 8.8 | BREADTH 5.25 | RISK 2.5
#   (was API 15 | POTENTIAL 22.5 | PROOF 10.5 | GAP 11.75 | ECON 12.5 | PRODUCE 10 | PASSIVE 10 | BREADTH 5.25 | RISK 2.5)
# The freed 7 points go to PROOF +5.5 (the evidence a tool is real, which an unverified regex tag cannot fake), GAP +0.95, POTENTIAL +0.8, PRODUCE +1.2;
# PASSIVE -1.2 because PASSIVE already pays 4.5 vs 2-3.5 for any bot-drivable (API) tool, so API was still being counted twice.
W_H90 = dict(API=.32, GAP=.22, RISK=.10, ECON=.14, PROOF=.22)
W_H12 = dict(POTENTIAL=.32, PRODUCE=.28, PASSIVE=.22, GAP=.18)
W_H36 = dict(POTENTIAL=.30, PROOF=.30, ECON=.25, BREADTH=.15)
assert all(abs(sum(w.values()) - 1) < 1e-9 for w in (W_H90, W_H12, W_H36))
# Unverified (regex) function tags: GAP and POTENTIAL rest on them, so a deal scored on a regex tag loses TAG_UNVERIFIED points until a hand tag lands
# (hand-tagged deals are not discounted). A regex-tagged Buy/Test then goes through verify_deal.auto_verify() (never a 'Verify' verdict).
TAG_UNVERIFIED = 3.0
# A weighted average of 0-5 lenses compresses: after the Dec 3 tightening the catalog had 2 deals at 80+ but 64 at 70-79 (a lump, no top). Above the Buy line each
# weighted point therefore counts STRETCH_K times, so only deals strong on nearly every lens reach 80+. 70 stays 70, so Buy/Watch/Skip cut points are unchanged;
# H90/H12/H36 are the weighted horizon averages BEFORE the stretch (display only).
STRETCH_PIVOT, STRETCH_K = 70.0, 1.5
def standout_stretch(raw):
    return round(min(100.0, raw if raw <= STRETCH_PIVOT else STRETCH_PIVOT + STRETCH_K * (raw - STRETCH_PIVOT)), 1)
API_CACHE = load_cache(os.environ.get('APPSUMO_API_CACHE', f'{A}/v8/api-verified-cache.json'))
def _load_gate_cache(path):
    """Accept either a flat {slug: record} map (build_dossier.py --write-gates-cache) or {records: {...}}."""
    try:
        raw = json.load(open(path)) or {}
    except Exception:
        return {}
    recs = raw.get('records') if isinstance(raw.get('records'), dict) else raw
    if not isinstance(recs, dict):
        return {}
    return {k: v for k, v in recs.items() if isinstance(v, dict) and 'ai_key_requirement' in v}

GATE_CACHE = _load_gate_cache(os.environ.get('APPSUMO_GATES_CACHE', f'{A}/v8/gates-verified-cache.json'))   # written by build_dossier.py --write-gates-cache
OWNED_ROWS = G.load_owned_rows(f'{A}/capabilities.csv')
I = re.I
FUNC_RX = dict(FUNC)

# ---------- text helpers ----------
def strip(x): return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', str(x or ''))).replace('\u2019', "'").replace('\u2018', "'")
def head_text(d): return strip(' '.join([d.get('name') or '', d.get('card_description') or '', str(d.get('overview_text') or '')[:700]]))
def body_text(d):
    p = [d.get('name'), d.get('card_description'), d.get('overview_text'), d.get('story_text'), ' ; '.join(map(str, d.get('features') or [])),
         ' ; '.join(map(str, d.get('terms') or []))]
    p += [f"{q.get('q')} {q.get('a')}" for q in d.get('faqs') or []]
    p += [f"{q.get('title')} {q.get('text')} {q.get('founder_reply') or ''}" for q in d.get('top_questions') or []]
    p += list(map(str, d.get('founder_posts') or []))
    for pl in d.get('plans') or []: p += list(map(str, pl.get('features') or [])) + list(map(str, pl.get('limits') or []))
    return strip(' '.join(map(str, [x for x in p if x])))
def sentences(t): return [s for s in re.split(r'(?<=[.!?;])\s+|\s\|\|\s', t) if s]
NOT_ROUTE = re.compile(r"(your|own|provider'?s?) (\w+ )?api keys?|api[- ]based usage|api usage|wordpress rest api|rest api using an application password|\?\s*$", I)

NEG = re.compile(r"\b(no|not|don'?t|doesn'?t|isn'?t|aren'?t|without|lacks?|coming soon|in development|planned|roadmap|future|soon|add-?on|bespoke|partner(-| )only|enterprise only|currently (only|working))\b", I)
KIND = {'api': re.compile(r'\b(rest )?api\b|openai-compatible|endpoint', I), 'mcp': re.compile(r'\bmcp\b', I),
        'hook': re.compile(r'webhooks?|zapier|make\.com|\bn8n\b|pabbly|integromat', I)}
MCP_CLIENT = re.compile(r'(custom|external|your( own)?|connect\w*( to)?|bring your own) (\w+ ){0,2}mcp (integrations?|servers?|tools?|connections?)', I)
SELF_RUNNING = {'autoblog_publish', 'ai_business_agent'}   # the tool itself runs the pipeline on a schedule (no bot call needed)
SELF_RX = re.compile(r'auto-?publish\w*|on autopilot|schedul\w+ .{0,25}publish\w*|heartbeat|runs? (itself|automatically|24/7)|while you sleep', I)
ROUTE_PTS = {'api': 5, 'mcp': 5, 'hook': 4, 'mcp_client': 3.5, 'agent': 4, 'csv': 3, 'browser': 2, 'none': 0}

def deal_level_route(t):
    pc, nc = C.Counter(), C.Counter()
    for s in sentences(t):
        if NOT_ROUTE.search(s): continue          # questions, BYOK keys, the target CMS's API are not a bot route
        for k, rx in KIND.items():
            if rx.search(s):
                kk = 'mcp_client' if k == 'mcp' and MCP_CLIENT.search(s) and not re.search(r'mcp server|remote mcp|hosted mcp|our mcp', s, I) else k
                (nc if NEG.search(s) else pc)[kk] += 1
    # positive wins only with more positive than negative sentences; a tie/loss is a conflict for human recheck
    pos = {k for k in pc if pc[k] > nc.get(k, 0)}
    conflict = {k for k in pc if k not in pos} | {k for k in pos if nc.get(k, 0) and pc[k] < 2 * nc[k]}
    return pos, {k for k in nc if k not in pc} | {k + '?' for k in conflict}

def kv(lim):
    m = re.match(r'\s*(.+?):\s*(.+)$', str(lim)); return (m.group(1).strip(), m.group(2).strip()) if m else (str(lim).strip(), 'Yes')
def is_yes(v): return not re.match(r'^(no|n/?a|none|0|-|—|coming soon|soon)\b', v.strip(), I)
def num(v):
    v = v.replace(',', '');
    if re.search(r'unlimited', v, I): return float('inf')
    m = re.search(r'(\d+(\.\d+)?)\s*(m|k)?\b', v, I)
    if not m: return None
    x = float(m.group(1)); return x * (1e6 if (m.group(3) or '').lower() == 'm' else 1e3 if (m.group(3) or '').lower() == 'k' else 1)

KEYFEAT = re.compile(r'\bapi\b|mcp|webhook|zapier|pabbly|\bagent\b|automat|protection|alerts?|publish|export|bulk|integration|branded portal|1,500\+ apps|ads\b|source (code|download)', I)
ROUTE_ONLY = re.compile(r'^\W*(public |rest |full )?(api|mcp|webhooks?|zapier|make|n8n)\b', I)   # bv already handles these
AGENCY = re.compile(r'white[- ]?label|share .* url|team|seats?|members?|co-?workers|sub-?users|agency|byok', I)
CAPACITY = re.compile(r'credits?|minutes?|articles?|images?|video|messages?|tokens?|keywords?|requests?|runs?|queries|generations?|prompts?|trainings?|templates?|tasks?|records|enrichments|monitors|drafts|searches|words', I)

def plans_of(d):
    ps = [p for p in d.get('plans') or [] if p.get('is_active', True)]
    return sorted(ps, key=lambda p: (float(p.get('price') or 0), p.get('tier') or 0))

def tier_rows(d):
    """per-tier {feature: value} from plan limits + comparison_table (table keys matched by plan name; orphan numeric ids ignored)."""
    ps = plans_of(d); rows = [dict(kv(l) for l in (p.get('limits') or [])) for p in ps]
    byname = {p['name']: i for i, p in enumerate(ps)}
    for r in d.get('comparison_table') or []:
        for k, v in (r.get('by_tier') or {}).items():
            if k in byname: rows[byname[k]].setdefault(strip(r['feature']), strip(v))
    return ps, rows

def tier_routes(d, t, ovr):
    ps, rows = tier_rows(d); pos, neg = deal_level_route(t)
    out = []
    for row in rows:
        got, seen_kind = set(), set()
        for f, v in row.items():
            if NOT_ROUTE.search(f): continue
            for k, rx in KIND.items():
                if rx.search(f):
                    seen_kind.add(k)
                    if is_yes(v): got.add('mcp_client' if k == 'mcp' and MCP_CLIENT.search(f) else k)
        for k in pos:   # deal-level positive mention applies to tiers that have no explicit row for that kind
            if k == 'mcp_client' or k not in seen_kind: got.add(k)
        out.append(got)
    if ovr.get('route_by_tier'):
        for i, g in enumerate(ovr['route_by_tier']): out[i] = set(g)
    return ps, rows, out, pos, neg

def route_pts(kinds, fallback): return max([ROUTE_PTS[k] for k in kinds] + [fallback])

RUNTIME_RX = {
 'local_only': re.compile(r"run (only )?on (a |the )?desktop agent|runs? on your (own )?(computer|pc|machine)|in your browser, not in our cloud|computer must be (on|running)|desktop agent installed", I),
 'browser_extension': re.compile(r"(chrome|browser) extension (is )?(required|needed)|needs? the (chrome |browser )?extension|only works? (as|via|through) (a|the) (chrome|browser) extension", I),
 'hybrid': re.compile(r"desktop app|electron app|local (agent|runner)|install\w* (it )?(on|to) your (computer|pc|mac)", I)}
def runtime_model(t, ovr, head=''):
    if ovr.get('runtime'): return ovr['runtime'], 'verified (audit)'
    if RUNTIME_RX['local_only'].search(t) and not re.search(r'cloud execution (is )?(included|available)|runs in (our|the) cloud', t, I): return 'local_only', 'text'
    if RUNTIME_RX['browser_extension'].search(t): return 'browser_extension', 'text'
    if head and re.search(r'(chrome|browser) extension', head, I) and not re.search(r'web app|dashboard|\bapi\b|cloud', head, I): return 'browser_extension', 'headline: product is an extension'
    m = RUNTIME_RX['hybrid'].search(t)
    if m: return 'hybrid', 'text: ' + t[max(0, m.start() - 50):m.end() + 50]
    return 'cloud', 'default (no local-runtime text)'

CR = {'expiring': re.compile(r'(valid|expires?|expire)\s+(for|within|after|in)\s+\d+\s+days|starter (credits|pack)', I),
      'one_time': re.compile(r'one[- ]time (ai )?(credits?|pool|amounts?|minutes?|allowances?)|do(es)? not (refill|renew|reset)|never expire|for the life of (your|the) account|no monthly credits|lifetime (pool|allowance)', I),
      'monthly': re.compile(r'(per|/|a|each) ?month|monthly|/mo\b|renews? (every|each) month', I),
      'unlimited': re.compile(r'unlimited \(?(fair use|inference|generations?|usage|credits?|runs?|articles?|posts?)|unlimited\b.{0,30}fair use|no per-(message|token) fees', I),
      'byok': re.compile(r'\bbyok\b|bring your own (ai |openai |api )?key|your own (openai |ai |api )?key', I),
      'delayed': re.compile(r'(\d{2})% (of the credits )?(will )?(auto-?)?unlock\w*\D{0,30}(\d{2,3}) days|unlock\w* (on|after) day (\d+)', I)}
def credit_model(d, t, rows, ovr):
    if ovr.get('credit_model'): return ovr['credit_model'], ovr.get('credit_note', 'verified (audit)')
    lim = ' ; '.join(f'{k}: {v}' for r in rows for k, v in r.items())
    pos_monthly = bool(CR['monthly'].search(lim)) or any(CR['monthly'].search(s) and not NEG.search(s) and CAPACITY.search(s) for s in sentences(' '.join(map(str, d.get('features') or []))))
    one = bool(CR['one_time'].search(lim + ' ' + t)); exp = bool(CR['expiring'].search(lim + ' ' + t)) and one or bool(re.search(r'starter credits?.{0,80}valid for \d+ days', t, I))
    if re.search(r'no monthly credits|do(es)? not refill each month', t, I): pos_monthly = False
    unl = bool(CR['unlimited'].search(lim + ' ' + t)); byok = bool(CR['byok'].search(lim + ' ' + t))
    dl = CR['delayed'].search(t); note = []
    if dl: note.append('delayed_unlock: ' + dl.group(0)[:80])
    has_capacity = any(CAPACITY.search(k) for r in rows for k in r)
    if exp and not pos_monthly: m = 'expiring_pool'
    elif one and not pos_monthly: m = 'one_time_pool'
    elif one and pos_monthly: m = 'monthly_refill+one_time'
    elif pos_monthly: m = 'monthly_refill'
    elif unl: m = 'unlimited'
    elif byok: m = 'byok'
    elif has_capacity: m = 'unclear_capacity'
    else: m = 'feature_license'
    if dl: m += '+delayed_unlock'
    return m, '; '.join(note) or 'text'

# Dec 3 2026: ECON used to be credit model only (mean 4.08/5: feature_license and monthly_refill, 71% of the catalog, scored 4.5). An ordinary LTD is now 3.0;
# the rest of the range must be earned: unlimited, a cheap entry tier, or a tier step that gives >=2x capacity per dollar.
ECON = {'unlimited': 4.0, 'feature_license': 3.0, 'monthly_refill': 3.0, 'byok': 3.0, 'monthly_refill+one_time': 2.5, 'unclear_capacity': 2.5,
        'one_time_pool': 1.0, 'expiring_pool': 0.25}
def econ_pts(cm, entry_price=None, step_up=False):
    base = ECON.get(cm.replace('+delayed_unlock', ''), 2.5) - (1 if 'delayed_unlock' in cm else 0)
    if entry_price is not None:   # list price of the entry tier
        base += 0.75 if entry_price <= 29 else 0.25 if entry_price <= 49 else 0 if entry_price < 80 else -0.25 if entry_price < 120 else -0.5
    return round(max(0, min(5, base + (0.5 if step_up else 0))), 2)
LONG_TERM_FAIL = ('one_time_pool', 'expiring_pool')

def feature_fingerprint(d):
    """Digest of listing feature and plan text. Hand audits pin `functions`, so a later
    rollout (a new feature bullet, plan limit, or API/MCP line) would otherwise leave
    the stored score row unchanged. The digest is recorded on `why` and does not
    change the numeric score or the pinned function tags."""
    lines = []
    for f in (d or {}).get('features') or []:
        t = strip(f).lower()
        if t: lines.append('f:' + t)
    for pl in (d or {}).get('plans') or []:
        name = strip(pl.get('name') or '').lower()
        for key in ('features', 'limits'):
            for f in pl.get(key) or []:
                t = strip(f).lower()
                if t: lines.append(key[0] + ':' + name + ':' + t)
    blob = '\n'.join(sorted(set(lines)))
    if not blob: return ''
    return hashlib.sha256(blob.encode('utf-8')).hexdigest()[:12]


def functions(d, ovr):
    """primary = first tag that matches the deal's name + card (what the vendor says it IS); else the headline (700 chars of overview);
    else the tag with >=3 body hits (most hits wins). v8.1: body-only single hits no longer decide the primary function."""
    if ovr.get('functions'): return ovr['functions'][0], list(ovr['functions'])
    card = strip(' '.join([d.get('name') or '', d.get('card_description') or ''])); h, b = head_text(d), body_text(d)
    allf = [k for k, rx in FUNC if rx.search(b)]
    prim = next((k for k, rx in FUNC if rx.search(card)), None) or next((k for k, rx in FUNC if rx.search(h)), None)
    if not prim:
        cnt = {k: len(rx.findall(b)) for k, rx in FUNC if k in allf}; best = max(cnt, key=cnt.get) if cnt else None
        prim = best if best and cnt[best] >= 3 else 'other'
    return prim, list(dict.fromkeys([prim] + allf))

# ---------- owned stack (bug 8 + 9) ----------
def load_owned():
    owned, dropped = [], []
    for r in csv.DictReader(open(f'{A}/capabilities.csv')):
        blob = ' '.join(r[k] for k in ('gotchas', 'plan_limits', 'verification', 'tier_owned'))
        if r['usefulness_rerated'] in INACTIVE_USEFULNESS or INACTIVE_RX.search(blob): dropped.append(r['name']); continue
        t = ' '.join(r[k] for k in ('name', 'key_features'))
        f = {k for k, rx in FUNC if rx.search(t)} | OWNED_FUNC_ADD.get(r['name'], set())
        for pool in re.split(r';\s*', r['capability_pool'] or ''): f |= POOL2FUNC.get(pool.strip(), set())
        f -= OWNED_FUNC_DROP.get(r['name'], set())
        owned.append((r['name'], f))
    owned += [(n, set(f)) for n, f in OWNED_EXTRA]
    return owned, dropped

def gap(prim, funcs, owned):
    cov = {f: [n for n, of in owned if f in of] for f in funcs}
    sec = [f for f in funcs if f != prim]
    c = (2 * bool(cov.get(prim)) + sum(bool(cov[f]) for f in sec)) / (2 + len(sec))
    return round(1 + 4 * (1 - c), 2), cov.get(prim, []), {f: v for f, v in cov.items() if v and f != prim}

def resale_info(ps, rows, t):
    """v8.1: find the lowest tier that supports self-serve white-label resale. strong = white-label URL/portal/dashboard, sub-accounts,
    client portal, unlimited locations/businesses/clients; weak = generic white-label or an Agency-named plan (e.g. white-label reports only)."""
    strong = weak = None
    for i, (p_, r) in enumerate(zip(ps, rows)):
        s_ = any(STRONG_RESALE_KEY.search(k) and is_yes(v) for k, v in r.items()) or any(UNLIMITED_CLIENT_KEY.search(k) and re.search(r'unlimited', v, I) for k, v in r.items())
        w_ = any(WEAK_RESALE_KEY.search(k) and is_yes(v) for k, v in r.items()) or bool(re.search(r'\bagency\b|white[- ]?label|reseller', p_.get('name') or '', I))
        if s_ and strong is None: strong = i
        if w_ and weak is None: weak = i
    text = bool(SELF_SERVE_TEXT.search(t))
    idx = strong if strong is not None else weak
    return dict(strong=strong, weak=weak, idx=idx, text=text, any=(idx is not None) or text,
                level='strong' if strong is not None else 'weak' if weak is not None else 'text' if text else 'none')

def potential(funcs, best_route, prim, resale, ops_fit):
    hits = []
    for s in STREAMS:
        req = s.get('requires')
        if req == 'resale' and not resale['any']: continue
        if req == 'no_resale' and resale['any']: continue
        needs = s['needs']; m = [f for f in funcs if f in needs]
        if not m: continue
        base = needs[prim] if prim in needs else max(needs[f] for f in m) - 1.5
        sc = base
        if not s.get('ops') and best_route >= 4: sc += 0.5                   # bots can drive it
        if s['client'] and not resale['any']: sc -= 1.0                      # hands-on client work (no white-label/self-serve tier)
        if req == 'resale': sc += {'strong': 0.5, 'weak': 0.0, 'text': -0.5}[resale['level']]
        if s.get('ops') and ops_fit: sc += 0.5                               # multi-location / store-staff fit
        hits.append((round(max(0, min(5, sc)), 2), s))
    if not hits:
        return (1.0 if set(funcs) & ENABLER else 0.0), [], 'enabler only' if set(funcs) & ENABLER else 'no income model'
    hits.sort(key=lambda x: -x[0]); top = hits[0][0] + (0.5 if sum(h[0] >= 3 for h in hits) >= 2 else 0)
    return round(min(5, top), 2), hits, ''

def proof(d, today):
    n = int(d.get('review_count') or 0); rt = d.get('average_rating'); rt = float(rt) if rt not in (None, '') else PRIOR
    sh = (rt * n + PRIOR * 5) / (n + 5)
    p = 2.5 + 3 * (sh - PRIOR) + min(1.5, 0.5 * math.log10(n + 1)) + (0.5 if d.get('listing_type') in ('select', 'original', 'plus_exclusive') else 0) + (0.5 if 'customer-fave' in (d.get('tags') or []) else 0)
    fa = (d.get('vendor') or {}).get('founded_at'); age = None
    if fa:
        try: age = (today - dt.date.fromisoformat(str(fa)[:10])).days
        except Exception: age = None
    dist = d.get('rating_dist') or {}; low = int(dist.get('1', 0) or 0) + int(dist.get('2', 0) or 0)
    unproven = n <= 3 or (age is not None and age < 90) or (age is None and n < 10)
    conf = 'Unproven' if unproven else 'Thin' if n < 10 else 'Proven'
    why = ([f'{n} reviews'] if n < 10 else []) + ([f'vendor {age}d old'] if age is not None and age < 90 else []) + (['no vendor founded date'] if age is None else [])
    return round(max(0, min(5, p)), 2), conf, why, n, rt, low

def vendor_age_days(d, today):
    fa = (d.get('vendor') or {}).get('founded_at')
    try: return (today - dt.date.fromisoformat(str(fa)[:10])).days if fa else None
    except Exception: return None

def risk_pts(rd, cm, n, rt, age, low):
    """0-5. Dec 3 2026: was refund days only (60d = 5, so mean 4.90). Now 1.0 + refund window (0-2.0) + vendor maturity (-0.5..+0.5) + review record (-0.25..+1.5)
    - credit terms (-1.0..0). Average or unproven deal ~3.0-3.5; 4.5-5.0 needs a 60d refund AND an established vendor AND a large, strong review record AND clean credits."""
    r = 1.0 + (2.0 if (rd or 0) >= 60 else 1.0 if (rd or 0) >= 30 else 0 if rd == 0 else 0.5)
    r += 0.5 if age is not None and age >= 1095 else 0.25 if age is not None and age >= 365 else -0.5 if age is not None and age < 90 else 0
    sh = (rt * n + PRIOR * 5) / (n + 5) if rt is not None else PRIOR
    r += 1.5 if n >= 100 and sh >= 4.6 else 1.25 if n >= 50 and sh >= 4.5 else 0.75 if n >= 20 and sh >= 4.3 else 0.4 if n >= 10 and sh >= 4.0 else 0.15 if n >= 4 else -0.25
    if n >= 10 and low / n > 0.10: r -= 0.4
    c = cm.replace('+delayed_unlock', '')
    r -= 1.0 if c in LONG_TERM_FAIL else 0.5 if 'delayed_unlock' in cm else 0.25 if c == 'unclear_capacity' else 0
    return round(max(0, min(5, r)), 2)

def deadline(d):
    ds = d.get('dates') or {}; e = ds.get('timer_end_date') or ds.get('end_date'); ET = dt.timezone(dt.timedelta(hours=-5))
    sale = ((ds.get('timer_reason') or {}).get('sale_ends_at')) if isinstance(ds.get('timer_reason'), dict) else None
    tail = ''
    if sale:
        try: tail = '; sitewide sale discount ends ' + dt.datetime.fromisoformat(sale.replace('Z', '+00:00')).astimezone(ET).strftime('%b %-d %-I:%M %p ET') + ' (not the deal end)'
        except Exception: pass
    if not e: return None, 'open-ended (no end_date on this deal)' + tail
    try:
        t = dt.datetime.fromisoformat(str(e)).astimezone(ET)
        return t, 'deal ends ' + t.strftime('%b %-d %Y %-I:%M %p ET') + ' (re-fetch <15 min before quoting)' + tail
    except Exception: return None, str(e)

def tier_recs(ps, rows, routes, prim_streams, cart_idx):
    rp = [route_pts(r, 0) for r in routes]; best = max(rp) if rp else 0
    bv = next(i for i, x in enumerate(rp) if x == best) if rp else 0
    # minimum viable: lowest tier >= bv where every key (non-agency, boolean) feature that any tier turns on is on
    keyf = {f for r in rows for f, v in r.items() if KEYFEAT.search(f) and not AGENCY.search(f) and not ROUTE_ONLY.search(f) and not NOT_ROUTE.search(f) and v.lower() in ('yes', 'no', 'n/a', '-')}
    on_any = {f for f in keyf if any(is_yes(r.get(f, 'No')) for r in rows)}
    mvt = next((i for i in range(bv, len(rows)) if all(is_yes(rows[i].get(f, 'No')) for f in on_any)), bv)
    # value step-up: adjacent tier gives >= 2x more core capacity per price multiple
    rec, step_note = mvt, ''
    while rec + 1 < len(ps):
        a, b = rows[rec], rows[rec + 1]; pm = float(ps[rec + 1]['price']) / max(1, float(ps[rec]['price'])); best_ratio = 0; why = ''
        for f in a:
            if CAPACITY.search(f) and f in b:
                x, y = num(a[f]), num(b[f])
                if x and y and x != float('inf') and y != float('inf') and y > x and (y / x) / pm > best_ratio: best_ratio, why = (y / x) / pm, f
        if best_ratio >= 2: rec += 1; step_note = f'step-up: {why} x{best_ratio:.1f} per $'
        else: break
    over = ''
    if cart_idx is not None and cart_idx > rec:
        diff = [f for f in rows[cart_idx] if rows[cart_idx].get(f) != rows[rec].get(f)]
        feat = [f for f in diff if not CAPACITY.search(f) and not AGENCY.search(f) and not re.search(r'apps?|sites?|locations?|businesses|brands|domains?|storage|workspaces?|events|history|slots|saves?|codes?|series|limit', f, I)]
        kind = 'capacity/seats/agency only' if not feat else 'adds: ' + ', '.join(feat[:4])
        over = f"OVERPAY ${(float(ps[cart_idx]['price']) - float(ps[rec]['price'])) * PRICE_FACTOR:.2f} ({kind})"
    return bv, mvt, rec, step_note, over, best


# ---------- v8.2: API lens (api_status / api_score / api_unlock_tier / api_note / api_source / api_verified_at) ----------
# api_status is one of 5 values; there is NO 'unknown'. A deal with no override, no verify_api.py cache record and no AppSumo-page evidence is
# `pending` (api_status None): a pipeline state, capped at Watch, excluded from Buy/Test and never shown as an API badge.
CORE = {'api', 'mcp', 'hook'}
NO_API_RX = re.compile(r"(?<!with )(?<!and )\bno (public |rest |open |current )?(api|mcp|webhooks?)\b(?! keys?| calls?| setup| needed| required| to )|(api|mcp|webhooks?)( access| support| integration)?:? (is |are )?(not (available|supported|included|offered)|unavailable)|(does(n't| not)|do(n't| not)) (currently )?(have|offer|support|provide) (a |an |any )?(public )?(rest )?(api|mcp|webhooks?)|without (an? )?(public )?api(?! keys?)", I)

def api_overrides_route(slug, n):
    """per-tier route kind-sets from a verified API override (feeds tier_routes/tier_recs through OVR['route_by_tier'])."""
    ov = API_OVR.get(slug)
    if n == 0: return None
    if not ov:
        rec = API_CACHE.get(slug)             # verified by verify_api.py: route kinds follow the verified status (so ROUTE_GATE agrees with api_status)
        if not rec: return None
        k = {'api_and_mcp': {'api', 'mcp'}, 'api': {'api'}, 'mcp': {'mcp'}, 'webhook_only': {'hook'}}.get(rec['api_status'], set())
        ft = min(int(rec.get('api_unlock_idx') or 0), n)
        return [set() for _ in range(ft)] + [set(k) for _ in range(n - ft)]
    if ov.get('status') == 'no_api': return [set() for _ in range(n)]
    ft = min(ov.get('from_tier', 0), n)
    return [set(ov.get('pre', set())) for _ in range(ft)] + [set(ov['kinds']) for _ in range(n - ft)]

def no_api_text(d):
    """vendor-authored text where a 'no API' statement can be trusted (excludes buyers' questions and reviews)."""
    p = [d.get('name'), d.get('card_description'), d.get('overview_text'), d.get('story_text'), ' ; '.join(map(str, d.get('features') or [])), ' ; '.join(map(str, d.get('terms') or []))]
    p += [f"{q.get('q')} {q.get('a')}" for q in d.get('faqs') or []]
    p += [str(q.get('founder_reply') or '') for q in d.get('top_questions') or []] + list(map(str, d.get('founder_posts') or []))
    return strip(' '.join(map(str, [x for x in p if x])))

def api_eval(d, t, ps, rows, routes, pos, neg, slug):
    ov = API_OVR.get(slug); n = len(ps); prices = [float(p['price']) for p in ps]
    appsumo_url = d.get('url') or f'https://appsumo.com/products/{slug}/'; fdate = str(d.get('fetched_at') or '')[:10]
    out = dict(status=None, score=2.0, tier=None, tier_price=None, note='API verification pending: not yet checked against the vendor site (queued for verify_api.py)', source='', verified_at='', ltd='', basis='', pending=True,
               bot_drivable=False, usable=True, kinds=set(), conflict=False)
    if not n: return out
    conflict = {k[:-1] for k in neg if k.endswith('?')}
    def fin(st, idx, ltd, src, vat, note, basis, bot_usable=True, tier_assumed=False, conf=False):
        sc = score_api(st, idx, prices, ltd, bot_usable, tier_assumed, conf)
        tier = None if st == 'no_api' else ps[idx]['name'] + (' (assumed: page does not state the tier)' if tier_assumed else '')
        out.update(status=st, score=sc, tier=tier, tier_price=None if st == 'no_api' else round(prices[idx] * PRICE_FACTOR, 2), note=note[:240], source=src, verified_at=vat, ltd=ltd, basis=basis,
                   pending=False, bot_drivable=(st != 'no_api' and bot_usable), usable=bot_usable, conflict=conf); return out
    # 1. hand-verified override (every entry carries a source URL + date)
    if ov:
        if ov.get('status') == 'no_api': return fin('no_api', 0, 'confirmed', ov.get('url', appsumo_url), ov.get('verified_at', '2026-12-01'), ov['note'], ov.get('basis', 'verified_override'))
        per = [status_of(r & CORE) for r in routes]; ranked = [(API_BASE[st], i) for i, st in enumerate(per) if st]
        if ranked:
            best = max(b for b, _ in ranked); idx = next(i for b, i in ranked if b == best)
            return fin(per[idx], idx, ov.get('ltd', 'confirmed'), ov.get('url', appsumo_url), ov.get('verified_at', '2026-12-01'), ov['note'], ov.get('basis', 'verified_override'), ov.get('bot_usable', True), ov.get('tier_assumed', False))
    # 2. verify_api.py cache (AppSumo page + vendor site crawl)
    rec = API_CACHE.get(slug)
    if rec:
        idx = min(int(rec.get('api_unlock_idx') or 0), n - 1)
        return fin(rec['api_status'], idx, rec.get('api_ltd_access', 'confirmed'), rec.get('api_source') or appsumo_url, rec.get('api_verified_at', ''), rec.get('api_note', ''), rec.get('api_basis', 'verify_api'), rec.get('bot_usable', True), False, bool(rec.get('api_conflict')))
    # 3. definitive evidence on the AppSumo page itself (tier rows or vendor-authored text)
    # v8.2: only structured tier-table rows count as positive page evidence here. Prose is NOT trusted for positives (buyer questions and marketing copy
    # produced false hits, e.g. a question 'does it have an API?'): prose-only claims stay `pending` until verify_api.py reads the AppSumo page AND the vendor site.
    def _tk(r): return {k for k in CORE if any(KIND[k].search(f) and not NOT_ROUTE.search(f) and not (k == 'mcp' and MCP_CLIENT.search(f)) and is_yes(v) for f, v in r.items())}
    per = [status_of(_tk(r)) for r in rows] if rows else [None] * n
    ranked = [(API_BASE[st], i) for i, st in enumerate(per) if st]
    if ranked:
        best = max(b for b, _ in ranked); idx = next(i for b, i in ranked if b == best); st = per[idx]; kinds = _tk(rows[idx])
        ev = next((f'{f}: {v}' for f, v in rows[idx].items() if not NOT_ROUTE.search(f) and any(rx.search(f) for rx in KIND.values()) and is_yes(v)), None); basis = 'appsumo_tier_table'
        if not ev: ev = 'tier table'
        where = 'all plans' if idx == 0 else f"from {ps[idx]['name']}"
        return fin(st, idx, 'confirmed', appsumo_url, fdate, f'{API_LABEL[st]} {where} per AppSumo page: {ev}', basis, True, False, bool(conflict & kinds))
    seen_rows = any(not NOT_ROUTE.search(f) and not (KIND['mcp'].search(f) and MCP_CLIENT.search(f)) and any(rx.search(f) for rx in KIND.values()) for r in rows for f in r)
    nt = no_api_text(d); m = NO_API_RX.search(nt)
    if m and not re.search(r'\bapi\b', nt[m.start():m.end() + 70], I): m = None     # a No about MCP/webhooks only does not settle the REST API
    if seen_rows or m:
        ev = 'tier table lists API/MCP/webhook rows as No on every tier' if seen_rows else '"' + nt[max(0, m.start() - 40):m.end() + 50].strip() + '"'
        return fin('no_api', 0, 'confirmed', appsumo_url, fdate, 'Confirmed no API/MCP/webhook per AppSumo page: ' + ev, 'appsumo_tier_table' if seen_rows else 'appsumo_text')
    return out        # pending

def score(d, v7, owned, today, cart_tier=None, owned_slug=None):
    slug = d['slug']; ovr = OVR.get(slug, {}); t = body_text(d)
    rbt = api_overrides_route(slug, len(plans_of(d)))
    if rbt is not None: ovr = dict(ovr, route_by_tier=[list(x) for x in rbt])
    ps, rows, routes, pos, neg = tier_routes(d, t, ovr)
    fb = {'csv': 3, 'browser': 2, 'none': 0}.get((v7 or {}).get('route', ''), 2)   # v7 api/api_higher are re-checked, not trusted
    prim, funcs = functions(d, ovr)
    if slug in MISTAG: prim, funcs = 'other', ['other']
    if ovr.get('self_running_agent') or (prim in SELF_RUNNING and SELF_RX.search(t)): ovr = dict(ovr, self_running_agent=True); fb = ROUTE_PTS['agent']
    rt_model, rt_src = runtime_model(t, ovr, head_text(d))
    cm, cm_note = credit_model(d, t, rows, ovr)
    cart_idx = next((i for i, p in enumerate(ps) if cart_tier and re.fullmatch(cart_tier, p['name'], I)), None)
    bv, mvt, rec, step, over, best_rp = tier_recs(ps, rows, [r | ({'agent'} if ovr.get('self_running_agent') else set()) for r in routes], None, cart_idx)
    L = {}
    L['ROUTE'] = max(best_rp, fb if not routes or best_rp == 0 else 0)
    if not RUNTIME_LABEL_ONLY and rt_model in NON_CLOUD: L['ROUTE'] = min(L['ROUTE'], 1)
    # v8.2: ROUTE is now a GATE only (caps + PASSIVE); it carries no weight. The weighted lens is API.
    A2 = api_eval(d, t, ps, rows, [r | ({'agent'} if ovr.get('self_running_agent') else set()) for r in routes], pos, neg, slug)
    if not A2['usable']: L['ROUTE'] = min(L['ROUTE'], 2)
    L['API'] = A2['score']   # pending rows use a neutral provisional 2.0 for the total only; they are capped at Watch below and never published as Buy/Test
    bot_drivable = bool(A2['bot_drivable']) or bool(ovr.get('self_running_agent'))
    L['GAP'], cov_prim, cov_sec = gap(prim, funcs, owned)
    if prim == 'other': L['GAP'] = 2.5          # no functional tag -> neutral, never a free 'no overlap' 5
    resale = resale_info(ps, rows, t); ops_fit = bool(OPS_FIT.search(t[:8000]))
    L['POTENTIAL'], hits, pnote = potential(funcs, 0, prim, resale, ops_fit)   # v8.2: the +0.5 'bots can drive it' bonus moved into the API lens (no double count)

    top_s = hits[0][1] if hits else None; group = top_s['group'] if top_s else ''; is_ops = bool(top_s and top_s.get('ops'))
    cls = [k for k, rx in ASSET.items() if rx.search(t[:6000])]
    L['PRODUCE'] = round(1 + min(4, 1.0 * len(cls)), 2)   # asset classes only (no double count with POTENTIAL)
    client = bool(top_s) and top_s['client']; build_once = bool(top_s) and top_s['build_once']
    if is_ops: L['PRODUCE'] = max(L['PRODUCE'], 3.0)   # RTM_OPS: hours saved stands in for 'assets produced'
    pas = None if RUNTIME_LABEL_ONLY else {'local_only': 0, 'browser_extension': 0.5}.get(rt_model)
    if pas is None:
        pas = 4.5 if bot_drivable else (3.5 if build_once else 2)   # v8.2: boolean gate from api_status/self-running (hands-off question), no API points here
        if rt_model == 'hybrid' and not RUNTIME_LABEL_ONLY: pas -= 0.5
        if client: pas -= 1
    L['PASSIVE'] = max(0, pas)
    L['ECON'] = econ_pts(cm, float(ps[0]['price']) * PRICE_FACTOR if ps else None, bool(step))
    L['PROOF'], conf, cwhy, n, rating, low = proof(d, today)
    rd = d.get('refundable_days'); L['RISK'] = risk_pts(rd, cm, n, rating, vendor_age_days(d, today), low)
    bots = [x for x in re.split(r'[;,]', (v7 or {}).get('bots_that_gain') or '') if x.strip() and 'none' not in x.lower()]
    L['BREADTH'] = [0, 2, 3, 4][len(bots)] if len(bots) < 4 else 5
    p = lambda x: x / 5 * 100
    H90 = sum(w * p(L[k]) for k, w in W_H90.items())
    H12 = sum(w * p(L[k]) for k, w in W_H12.items())
    H36 = sum(w * p(L[k]) for k, w in W_H36.items())
    tag_src = 'verified' if ovr.get('functions') else 'regex'
    if tag_src == 'regex': H90, H12, H36 = H90 - TAG_UNVERIFIED, H12 - TAG_UNVERIFIED, H36 - TAG_UNVERIFIED   # same points off every horizon, so total = .25 H90 + .40 H12 + .35 H36 still holds
    q = standout_stretch(.25 * H90 + .40 * H12 + .35 * H36)
    v = 'Buy' if q >= BUY else 'Watch' if q >= WATCH else 'Skip'; why = [f'{VERSION} {q}'] + ([f'-{TAG_UNVERIFIED:g} unverified regex function tag'] if tag_src == 'regex' else [])
    def cap(to, lab):
        nonlocal v
        order = ['Skip', 'Watch', 'Test', 'Buy']
        if v not in order: return
        if order.index(v) > order.index(to): v = to; why.append(f'cap->{to}: {lab}')
        else: why.append(f'also caps {to}: {lab}')
    dl, dl_txt = deadline(d); fetched = dt.datetime.fromisoformat(d['fetched_at'].replace('-0500', '-05:00')) if d.get('fetched_at') else None
    if d.get('has_ended') is True or (dl and fetched and dl < fetched): cap('Skip', 'deal ended (own end_date)')
    if rt_model in NON_CLOUD:
        if RUNTIME_LABEL_ONLY: why.append(f'LABEL runtime {rt_model} (label only, James t878u: never auto-Skip)')
        else: cap('Skip', f'runtime {rt_model} (no-PC rule)')
    if is_ops and (rt_model == 'cloud' or RUNTIME_LABEL_ONLY): why.append('RTM_OPS: staff use the UI, so no bot route is required (still check mobile app, multi-location and alert/export hooks)')
    elif L['ROUTE'] == 0 and A2['status'] is not None and not (build_once and L['POTENTIAL'] >= 3): cap('Skip', 'confirmed no API/bot route and no build-once stream')   # v8.2: a pending row is never a Skip (falls to Watch below)
    elif L['ROUTE'] <= 2 and build_once: cap('Watch', 'UI-only build-once tool (' + ('API pending' if A2['pending'] else 'no bot route') + ')')
    elif L['ROUTE'] <= 2: cap('Watch', ('API pending: ' if A2['pending'] else '') + 'browser/UI-only route')
    if cm.replace('+delayed_unlock', '') in LONG_TERM_FAIL: cap('Watch', f'{cm}: not a true lifetime deal')
    if rd == 0: cap('Watch', 'non-refundable')
    pot_gate = min(5, L['POTENTIAL'] + (0.5 if (bot_drivable and not is_ops) else 0))   # v8.2: gate keeps v8.1 cap semantics; the 0.5 is NOT added to the score
    if client and v == 'Buy' and pot_gate < 3.5: cap('Watch', 'income needs hands-on client selling (no white-label/self-serve tier)')
    if slug in MISTAG: cap('Watch', 'hand-read: regex mis-tag (' + MISTAG[slug] + ')')
    elif prim == 'other': cap('Watch', 'function untagged by regex -> needs a hand tag before Buy')
    if pot_gate < 3: cap('Watch', 'POTENTIAL < 3: weak or no passive income stream')
    if conf == 'Unproven':
        if low and n <= 3: cap('Watch', f'unproven with a {low}x 1-2 star review')
        cap('Test', 'Unproven (' + ', '.join(cwhy) + ') -> buy only rec tier inside refund window')
    if conf != 'Unproven' and 'no vendor founded date' in cwhy: why.append('FLAG vendor identity unpublished')
    if A2['pending']:
        cap('Watch', 'API verification pending (queued for verify_api.py): not publishable as Buy/Test'); why.append('FLAG API pending: total uses a provisional neutral API score of 2.0')
    elif A2['status'] == 'no_api' and v in ('Buy', 'Test'): why.append('FLAG confirmed no API: every automation goes through the UI/browser (more AI usage)')
    elif A2['ltd'] == 'not_stated' and v in ('Buy', 'Test'): why.append('FLAG vendor has an API/MCP/webhook but the AppSumo page does not say the lifetime deal includes it: ask the founder before buying')
    if neg and any(k.endswith('?') for k in neg): why.append('FLAG route evidence conflicts: ' + ','.join(sorted(k for k in neg if k.endswith('?'))))
    if v == 'Buy' and 'delayed_unlock' in cm: why.append('FLAG refund trap: part of credits unlock after refund window')
    if L['GAP'] <= 1.5 and v in ('Buy', 'Test'): cap('Watch', 'owned tools already cover the primary function: ' + ', '.join(cov_prim[:3]))
    # v8.2 cost/lock gates (Dec 4 2026): resolved from override -> verified cache -> AppSumo text; a pending gate is capped at Watch, never a free pass.
    gov = GATE_OVR.get(slug) or {}
    gres = G.resolve(d, slug, ps, rows, gov or None, None if gov else GATE_CACHE.get(slug), d.get('url'))
    gres['overlap'] = G.overlap_eval(d, prim, funcs, L['GAP'], OWNED_ROWS, cov_prim, cov_sec, gov.get('overlap'))
    gate = G.apply_gates(gres, dict(potential=pot_gate, gap=L['GAP'], prim=prim))
    if gate['cap']:
        order_g = ['Skip', 'Watch', 'Test', 'Buy']
        if order_g.index(v) > order_g.index(gate['cap']): v = gate['cap']; why.append('cap->' + gate['cap'] + ' (gate): ' + ' | '.join(gate['reasons']))
        else: why.append('gate also caps ' + gate['cap'] + ': ' + ' | '.join(gate['reasons']))
    if gate['flags'] and v in ('Buy', 'Test'): why.append('FLAG ' + ' | '.join(gate['flags'][:4]))
    gate_capped = bool(gate['cap'])
    # v8.2 (Dec 3 2026): automated verification replaces the old 'Verify' holding state. Deterministic, no AI calls.
    checked = gate_capped
    if tag_src == 'regex' and v in ('Buy', 'Test'):
        checked = True
        run_dt = dt.datetime.combine(today, dt.time(0, 0), dt.timezone(dt.timedelta(hours=-5)))
        av = auto_verify(d, prim=prim, funcs=funcs, func_rx=FUNC_RX, strip=strip, body=t, plans=ps, api=A2, credit_model=cm, confidence=conf, n_reviews=n,
                         rating=rating if d.get('average_rating') not in (None, '') else None, low_reviews=low or 0, runtime=rt_model, gap=L['GAP'], owned_cov=cov_prim,
                         deadline_dt=dl, run_dt=run_dt, verdict=v, gates=gate)
        why.append(verify_summary(av)); v = av['verdict']; tag_src = av['tag_src']
    # hand audit (overrides_v8.OVR `verdict`): the audited verdict is final, except that an ended deal is always Skip
    if ovr.get('verdict') in ('Buy', 'Test', 'Watch', 'Skip'):
        hv = ovr['verdict']; checked = True
        if d.get('has_ended') is True or (dl and fetched and dl < fetched): hv = 'Skip'
        if hv != v: why.append(f"hand-audit {ovr.get('audited', '')}: {v} -> {hv}: {ovr.get('audit_note', '')}")
        else: why.append(f"hand-audit {ovr.get('audited', '')}: {hv} confirmed: {ovr.get('audit_note', '')}")
        v = hv
    if gate['cap']:            # the gates are hard: a hand audit can never lift a deal above them
        order_g = ['Skip', 'Watch', 'Test', 'Buy']
        if order_g.index(v) > order_g.index(gate['cap']): why.append(f"gate re-applied over the hand audit: {v} -> {gate['cap']}"); v = gate['cap']; checked = True
    assert v in ('Buy', 'Test', 'Watch', 'Skip'), v
    # a verified downgrade also caps the score to its band, so a Watch never shows a Buy-range score (James Dec 3: 80+ must be rare and mean Buy-grade)
    if checked and q > {'Watch': BUY - 0.1, 'Skip': WATCH - 0.1}.get(v, 101):
        why.append(f'score capped to the {v} band by verification (was {q})'); q = round({'Watch': BUY - 0.1, 'Skip': WATCH - 0.1}[v], 1)
    v_pre_owned = v
    if owned_slug and slug in owned_slug: why.append(f'already owned ({owned_slug[slug]}) -> upgrade check only'); v = 'Owned'
    tn = lambda i: (ps[i]['name'], round(float(ps[i]['price']) * PRICE_FACTOR, 2)) if ps else ('', 0)
    ridx = resale['idx']; resale_hit = any(h[1].get('requires') == 'resale' for h in hits)
    best_resale = tn(ridx) if (ridx is not None and resale_hit) else None
    if best_resale and cart_idx is not None and cart_idx == ridx and cart_idx > rec:
        delta = (float(ps[ridx]['price']) - float(ps[rec]['price'])) * PRICE_FACTOR
        over = (over + f"; RESALE TIER: justified only if resold (break-even {delta / 49:.1f} customer-months at James's example $49/mo; not market data)")
        why.append('NOTE cart tier is the white-label resale tier, not the own-use tier')
    if best_resale and ovr.get('resale_note'): why.append('FLAG resale: ' + ovr['resale_note'])
    fp = feature_fingerprint(d)
    if fp: why.append('features fp ' + fp)   # change detection for hide/unhide; not a lens
    return dict(slug=slug, name=d.get('name'), q=q, v=v, v_pre_owned=v_pre_owned, api=A2, why=why, L=L, H90=round(H90, 1), H12=round(H12, 1), H36=round(H36, 1),
                primary_function=prim, functions=funcs, owned_overlap_primary=cov_prim, owned_overlap_other=cov_sec,
                streams=[(s['id'], sc, s['model'], s['path']) for sc, s in hits], potential_note=pnote,
                mvt_keyfeat=sorted({f for r in rows for f in r if KEYFEAT.search(f) and not AGENCY.search(f) and not ROUTE_ONLY.search(f)})[:8], runtime_model=rt_model, runtime_src=rt_src, credit_model=cm, credit_note=cm_note,
                entry_tier=tn(0), best_value_tier=tn(bv), best_resale_tier=best_resale, resale_level=resale['level'], opportunity=group, rtm_fit=(is_ops and ops_fit), minimum_viable_tier=tn(mvt), recommended_tier=tn(rec), step_note=step, overpay=over,
                gates=dict(ai=gres['ai'], locks=gres['locks'], overlap=gres['overlap'], usage_costs=gres['usage_costs'], pending=gres['pending'], lock_basis=gres['lock_basis'], lock_source=gres['lock_source'], verified_at=gres['verified_at'],
                           status=gate['status'], cap=gate['cap'], reasons=gate['reasons'], flags=gate['flags'], passed=gate['passed'], note=gov.get('note', '')),
                tag_src=tag_src, cart_tier=tn(cart_idx) if cart_idx is not None else None, confidence=conf, confidence_why=cwhy, reviews=n, rating=rating,
                route_kinds_best=sorted(routes[bv]) if routes else [], deal_level_neg=sorted(neg), deadline=dl_txt, refundable_days=rd)

CART_TIERS = {'aivolut-books': 'License Tier 4', 'local-rank-tracker': 'License Tier 5', 'zerowork': 'License Tier 4', 'prompt-architects': 'License Tier 2',
 'brainer': r'Tier 6.*', 'liniqo-0d3ec1ed': r'.*Signature.*', 'viralhunt-9ff89db2': r'.*Agency', 'opengraph': 'License Tier 3', 'markupgo': 'Plan 7',
 'structura': '3 Codes', 'blogtextify': 'License Tier 4|Tier 4.*', 'wpautoblogcom': '6 Codes', 'olvara': 'Agency', 'coursebox': 'License Tier 4',
 'neuroblock': '3 Codes', 'appmysite': 'License Tier 5', 'fluxnative': 'License Tier 3', 'twidgetio-9714b219': 'Business Plan',
 'courseglade-lms': r'.*Tier 2.*|.*Business.*', 'runner-ai': r'.*Tier 4.*|.*Max.*', 'rival-ads': r'Max', 'the-marketing-vault': r'Agency', 'leadocean': r'.*Tier 2.*'}

def per_function_cap(rows):
    byf = C.defaultdict(list)
    for z in rows:
        if z['v'] in ('Buy', 'Test'): byf[z['primary_function']].append(z)
    for f, zs in byf.items():
        zs.sort(key=lambda z: (-z['q'], z['recommended_tier'][1]))
        for z in zs[PER_FUNC:]: z['v'] = 'Watch'; z['why'].append(f'cap->Watch: 4th+ tool for {f}')

def write(rows, path, v7):
    with open(path, 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['slug', 'name', 'v7_verdict', 'v7_score', 'v8_verdict', 'v8_score', 'confidence', 'why', 'primary_function', 'tag_source', 'functions', 'owned_overlap_primary',
                    'potential_streams', 'runtime_model', 'credit_model', 'entry_tier', 'best_value_tier', 'minimum_viable_tier', 'best_own_use_tier', 'best_resale_tier', 'resale_signal', 'opportunity', 'rtm_fit', 'cart_tier', 'overpay',
                    'H90', 'H12', 'H36', 'api_score', 'route_gate', 'GAP', 'POTENTIAL', 'PRODUCE', 'PASSIVE', 'ECON', 'PROOF', 'RISK', 'BREADTH', 'reviews', 'rating', 'deadline_et', 'api_verify_state', 'api_status', 'api_score_100', 'api_unlock_tier', 'api_tier_price', 'api_note', 'api_source', 'api_verified_at', 'api_ltd_access', 'api_basis', 'verdict_pre_owned', 'scoring_version', 'ai_key_requirement', 'ai_key_providers', 'ai_key_note', 'ai_key_source', 'feature_plan_lock', 'feature_plan_lock_quote', 'overlap_level', 'overlap_tools', 'gate_status', 'gate_cap', 'gate_reasons', 'gate_flags'])
        for z in rows:
            r7 = v7.get(z['slug'], {}); L = z['L']
            w.writerow([z['slug'], z['name'], r7.get('v7_verdict', ''), r7.get('v7_score', ''), z['v'], z['q'], z['confidence'], '; '.join(z['why']), z['primary_function'], z['tag_src'],
                        '|'.join(z['functions']), '; '.join(z['owned_overlap_primary']), ' | '.join(f'{a} {b}: {c}' for a, b, c, _ in z['streams']), z['runtime_model'], z['credit_model'],
                        *[f'{x[0]} ${x[1]}' if x else '' for x in (z['entry_tier'], z['best_value_tier'], z['minimum_viable_tier'], z['recommended_tier'], z['best_resale_tier'])], z['resale_level'], z['opportunity'], z['rtm_fit'], f"{z['cart_tier'][0]} ${z['cart_tier'][1]}" if z['cart_tier'] else '', z['overpay'],
                        z['H90'], z['H12'], z['H36'], *[('' if (k == 'API' and z['api']['pending']) else L[k]) for k in ('API', 'ROUTE', 'GAP', 'POTENTIAL', 'PRODUCE', 'PASSIVE', 'ECON', 'PROOF', 'RISK', 'BREADTH')], z['reviews'], z['rating'], z['deadline'],
                        'pending' if z['api']['pending'] else 'verified', z['api']['status'] or '', '' if z['api']['pending'] else round(z['api']['score'] * 20), z['api']['tier'] or '', z['api']['tier_price'] if z['api']['tier_price'] is not None else '', z['api']['note'], z['api']['source'], z['api']['verified_at'], z['api']['ltd'], z['api']['basis'], z['v_pre_owned'], VERSION, *G.gate_columns(dict(ai=z['gates']['ai'], locks=z['gates']['locks'], overlap=z['gates']['overlap']), z['gates']).values()])

def owned_slugs():
    o = {}
    for r in csv.DictReader(open(f'{A}/capabilities.csv')):
        sl = re.sub(r'.*/products/', '', r['appsumo_url'] or '').strip('/ ')
        blob = ' '.join(r[k] for k in ('gotchas', 'plan_limits', 'verification', 'tier_owned'))
        # v8.1: same inactive/expired rule as load_owned() (36 rows on Nov 30), so a dead license never marks a deal Owned
        if sl and r['usefulness_rerated'] not in INACTIVE_USEFULNESS and not INACTIVE_RX.search(blob): o[sl] = r['name']
    return o

def main(run_cart=True):
    global OWNED_SLUG
    owned, dropped = load_owned(); OWNED_SLUG = owned_slugs()
    v7 = {r['slug']: r for r in csv.DictReader(open(V7))}
    cart = []
    for p in (sorted(glob.glob(f'{CART}/live-*.json')) if run_cart else []):
        d = json.load(open(p)); s = d['slug'] if d.get('slug') else os.path.basename(p)[5:-5]; d['slug'] = s
        cart.append(score(d, v7.get(s), owned, dt.date(2026, 12, 1), CART_TIERS.get(s)))
    if run_cart: write(cart, f'{OUTD}/backtest-cart-v8.2-2026-12-02.csv', v7)
    # Nov 30 catalog: newest stored JSON per slug (same loader rule as v7/common.py)
    lat = {}
    for p in sorted(glob.glob(f'{DB}/raw/*.json')) + sorted(glob.glob(f'{DB}/new/*/*.json')): lat[os.path.basename(p)[:-5]] = p
    cat = []
    for s, r7 in v7.items():
        if s not in lat: continue
        try: d = json.load(open(lat[s]))
        except Exception: continue
        d['slug'] = s
        if not d.get('plans'): continue
        z = score(d, r7, owned, CATALOG_DATE, owned_slug=OWNED_SLUG)
        if r7.get('verdict_basis', '').find('gone/ended') >= 0: z['v'] = 'Skip'; z['why'].append('cap->Skip: gone/ended per v7 seen.json')
        cat.append(z)
    per_function_cap(cat)
    order = {'Buy': 0, 'Test': 1, 'Watch': 3, 'Owned': 4, 'Skip': 5}; cat.sort(key=lambda z: (order[z['v']], -z['q']))
    write(cat, CATALOG_OUT, v7)
    return cart, cat, owned, dropped, v7

if __name__ == '__main__':
    cart, cat, owned, dropped, v7 = main()
    print('dropped owned rows:', len(dropped), dropped)
    for z in sorted(cart, key=lambda z: -z['q']):
        r7 = v7.get(z['slug'], {})
        print(f"{z['slug'][:20]:20} v7 {r7.get('v7_verdict','?'):5} {r7.get('v7_score','?'):>5} -> v8 {z['v']:5} {z['q']:5} {z['confidence']:8} | {z['primary_function']:20} gap {z['L']['GAP']} pot {z['L']['POTENTIAL']} rt {z['runtime_model']} cm {z['credit_model']} route {z['L']['ROUTE']} {z['route_kinds_best']}")
        print(f"     entry {z['entry_tier']} bv {z['best_value_tier']} mvt {z['minimum_viable_tier']} rec {z['recommended_tier']} {z['step_note']} | cart {z['cart_tier']} {z['overpay']} | {z['why'][1:]} | own {z['owned_overlap_primary'][:3]} | {[s[0] for s in z['streams']]}")
    print('catalog', len(cat), C.Counter(z['v'] for z in cat), 'v7:', C.Counter(v7[z['slug']]['v7_verdict'] for z in cat))
