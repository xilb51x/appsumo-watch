"""Rescore all 522 held AppSumo deals with the approved v6 rules (James, 11:51 PM ET Oct 29 2026).
Plain Python, no AI/model calls. Re-run:  python3 /workspace/appsumo/v6/rescore_v6.py
Reads only (never writes) v5 files:
  deal-db/full-reassess/reassess_ALL.csv      522 rows: price, role, overlap, free alt, bots, potential, trigger, refund
  deal-db/full-reassess/facts_A.jsonl, facts_B.jsonl  per-deal page facts: tiers, flags, integrations, end dates
  deal-db/scores_v5-2026-10-29.csv           official v5 verdicts (no numeric score in that file)
  deal-db/backtest-2026-10-29/deals.py + all_scored_22.csv   hand-set lens values for the 22 backtested deals
  /workspace/appsumo/v6/top_notes.py         short why / argue-against lines for the top 25 (written once, by hand)
Writes: /workspace/appsumo/reports/rescore-v6-522-2026-10-30.csv
v6 rules (CTO backtest-owned-2026-10-29.md, approved):
  R1 L2 cash = payback months from SOURCED savings only (<=3 mo 5, <=12 4, <=36 3, longer 2, no source 1).
     Only xAI+Cursor Grok usage ($65.10/mo, $0.0255/turn) is creditable; no deal removes a sourced Grok turn
     (offload-map TURNS_SAVED rows are owned tools only), so no deal has a sourced saving -> L2 <= 1.
     Unsourced income/James-minute estimates cap L2 at 1. A deal with no job at all (potential 1, price > 0) keeps 0.
  R2 enabler/operator tools: L3-L6 not applicable; total rescaled over the remaining weight.
     ASSUMPTION: CTO text says 'over 77' (W5: 6+5+4+8=23). Under W6 L3-L6 weigh 6+5+4+4=19, so the
     rescale is over 81. Role 'other' keeps all 12 lenses.
  R3 browser route on the saved box session: L10 = 2 and L7 = 2 (floor), instead of 0 / 1 in v5.
  R4 free route priced (Grok turns + setup + breakage + James minutes at $0.50). Only the 6 social posting tools
     have a priced free route in the files (Followr CSV with ~40 James min/mo = ~$20/mo EST); tool beats it by
     >= $5/mo so L9 >= 3. Other free routes are unpriced (no turn counts in files) and keep their L9.
  R5 free-route rule caps the verdict at Watch, never Skip.
  R6 money gates (12-mo payback, $15 rule, freeze, monthly cap, >$100) are removed from the quality score
     and reported as separate columns. $15 rule informational only; Nov 1 freeze / monthly cap only set a buy date.
Verdict: grade A >= 70 Buy-quality, B 50-69 Watch-quality, C < 50 Skip. Plain verdict:
  Buy only if grade A AND payback gate passes AND no Watch cap; Watch if A/B (or A blocked); Skip if C,
  floor rule fails, no bot route at all, or deal end date already passed per files.
"""
import csv, json, re, sys, os, datetime as dt
from zoneinfo import ZoneInfo
ET = ZoneInfo('America/New_York')
NOW = dt.datetime.now(ET)        # run time; 'next 7 days' = end date in [NOW, NOW+7d); ended = end date < NOW
DB = '/workspace/appsumo/deal-db'; OUT = '/workspace/appsumo/reports/rescore-v6-522-2026-10-30.csv'
sys.path.insert(0, f'{DB}/backtest-2026-10-29'); sys.path.insert(0, '/workspace/appsumo/v6')
from deals import D, SOCIAL8
try: from top_notes import NOTES
except ImportError: NOTES = {}
W5 = [10, 15, 6, 5, 4, 8, 10, 8, 10, 10, 4, 10]
W6 = [10, 15, 6, 5, 4, 4, 10, 8, 10, 14, 4, 10]
SOC6 = {'posteahora', 'socialclaw', 'bulkpublish', 'adaptlypost', 'postspread-79bdc126', 'sociahive'}   # CTO FREE_ROUTE rows
# CTO backtest routes for hand-set deals (backtest_owned.py DEALS); others detected below
CTO_ROUTE = {'pin-generator-automated-pinterest-marketing': 'csv', 'kingsumo-pro-plus-exclusive': 'browser',
             'zaprep-social-on-steroids': 'browser', 'candyicons': 'browser', 'krosspost': 'browser', 'cuescout': 'browser',
             'orchestra-ads': 'browser', 'posteahora': 'api', 'socialclaw': 'api', 'bulkpublish': 'api', 'adaptlypost': 'api',
             'postspread-79bdc126': 'api', 'sociahive': 'api', 'litlyx': 'api', 'seline': 'api', 'apix-drive': 'api',
             'nuwtonic': 'api', 'pixeldrive': 'api', 'mini-course-generator': 'browser'}

def grade(s): return 'A' if s >= 70 else 'B' if s >= 50 else 'C'
def total(L, W, skip36):
    idx = [i for i in range(12) if not (skip36 and 2 <= i <= 5)]
    return round(sum(L[i] / 5 * W[i] for i in idx) / sum(W[i] for i in idx) * 100, 1)

# ---------- load inputs ----------
R = {r['slug']: r for r in csv.DictReader(open(f'{DB}/full-reassess/reassess_ALL.csv'))}
F = {}
for fn in ('facts_A.jsonl', 'facts_B.jsonl'):
    for l in open(f'{DB}/full-reassess/{fn}'):
        x = json.loads(l); F[x['slug']] = x
V5 = {r['slug']: r for r in csv.DictReader(open(f'{DB}/scores_v5-2026-10-29.csv'))}
S22 = {r['slug']: r for r in csv.DictReader(open(f'{DB}/backtest-2026-10-29/all_scored_22.csv'))}
assert len(R) == 522, len(R)

API_RE = re.compile(r'\b(api|mcp|webhooks?|rest endpoint)\b', re.I)
NOAPI_RE = re.compile(r'\b(no|without|not)\b[^.;]{0,25}\b(api|mcp|webhook)', re.I)
GLUE_RE = re.compile(r'\b(zapier|make\.com|n8n|pabbly|integromat)\b', re.I)
CSV_RE = re.compile(r'\b(csv|bulk (upload|import|export)|google sheets?)\b', re.I)
NOSW_RE = re.compile(r'\b(mac ?os app|desktop app|windows app|ios app|android app|mobile app only|course|masterclass|academy|ebook|pdf guide|video series)\b', re.I)

def tier_text(x, entry_only):
    t = x.get('tiers') or []
    t = t[:1] if entry_only else t
    out = []
    for z in t:
        out += [str(v) for v in (z.get('limits') or z.get('features') or [])] + [str(v) for v in (z.get('flags') or [])]
    return ' '.join(out)

def route_of(slug, x):
    if slug in CTO_ROUTE: return CTO_ROUTE[slug], 'CTO backtest route'
    e, a = tier_text(x, True), tier_text(x, False)
    faq = ' '.join(x.get('faq_api') or []); fl = x.get('flags') or {}
    integ = ' '.join(x.get('integrations') or []); ov = str(x.get('overview') or '')
    if API_RE.search(e) and not NOAPI_RE.search(e): return 'api', 'API/MCP/webhook in entry tier'
    if (fl.get('api') or fl.get('mcp') or fl.get('webhook')) and not fl.get('api_negated'): return 'api_higher', 'API flag on deal page (tier not confirmed)'
    if (API_RE.search(a + ' ' + faq) and not NOAPI_RE.search(a + ' ' + faq)): return 'api_higher', 'API/MCP in a higher tier or FAQ'
    if GLUE_RE.search(integ + ' ' + faq + ' ' + a) or fl.get('zapier') or fl.get('make') or fl.get('n8n') or fl.get('pabbly'): return 'api_higher', 'Zapier/Make/n8n integration'
    if CSV_RE.search(a + ' ' + faq + ' ' + ov): return 'csv', 'CSV/bulk/Sheets mentioned'
    if NOSW_RE.search(x.get('name', '') + ' ' + ov[:400]) or NOSW_RE.search(slug.replace('-', ' ')): return 'none', 'course/desktop/mobile: no box route'
    return 'browser', 'web app; saved box browser session (v6 R3)'

def et(s):
    try: return dt.datetime.fromisoformat(s).astimezone(ET)
    except Exception: return None

def fmt(d): return d.strftime('%a %b %-d %Y %-I:%M %p ET')

def rubric(r, x, route, v6):
    """Lens values for deals without hand-set inputs. Plain mapping from the CBDO full-reassess fields."""
    p = int(r['potential_1to5'] or 1); ov = not r['owned_overlap'].lower().startswith('none')
    price = float(r['plus_price'] or 0); refund = r['refund_status'].lower()
    api = route in ('api', 'api_higher')
    L = [0] * 12
    L[0] = max(0, min(5, {1: 0, 2: 1, 3: 2, 4: 3, 5: 4}[p] + (1 if api else 0) - (1 if ov else 0)))
    L[1] = 0 if (p == 1 and price > 0) else 1                                      # R1: no sourced savings anywhere
    L[2] = min(2, max(0, p - 1)); L[3] = min(2, max(0, p - 2)); L[4] = min(2, max(0, p - 1)); L[5] = 0   # demand unproven
    L[6] = {'api': 4, 'api_higher': 3, 'csv': 3, 'browser': 2 if v6 else 1, 'none': 0}[route]
    if p == 1: L[6] = min(L[6], 1)
    L[7] = max(0, min(5, p - 1 + (1 if (not ov and p >= 3) else 0)))
    L[8] = (1 if p >= 3 else 0) if ov else {1: 0, 2: 1, 3: 2, 4: 3, 5: 4}[p]
    L[9] = {'api': 5, 'api_higher': 4, 'csv': 3, 'browser': 2 if v6 else 0, 'none': 0}[route]
    tx = str(x.get('taxonomy') or '')
    L[10] = (3 + (1 if api else 0)) if ('marketing' in tx or 'sales' in tx) and p >= 2 else (1 if p >= 2 else 0)
    L[11] = 4 if ('60' in refund or 'free' in refund or '365' in refund) else 3 if '30' in refund else 1
    return L

def floor_ok(L, skip36):
    # floor kept as in v5 and the CTO backtest code: L1, L2, L3, L5 or L9 >= 2 (L3/L5 still checked even when not scored)
    return any(L[i] >= 2 for i in (0, 1, 2, 4, 8))

rows = []; calib = []
for slug, r in R.items():
    x = F.get(slug, {}); price = float(r['plus_price'] or 0); role = r['role']
    skip36 = role in ('enabler', 'operator')
    route, route_why = route_of(slug, x)
    notes = []
    fw = (not r['owned_overlap'].lower().startswith('none')) or ('$0' in r['h12_36_vs_cheapest_alt'])
    if slug in D:
        d = D[slug]; src = 'hand-set (backtest deals.py)'
        L5l = list(d[5]); L6l = list(d[5]); fw = bool(d[3])
        calib.append((slug, d[5]))
        if L6l[1] > 1: notes.append(f'R1: L2 {L6l[1]}->1 (case is EST, not sourced)'); L6l[1] = 1
    else:
        src = 'rubric (CBDO fields)'
        L5l = rubric(r, x, route, False); L6l = rubric(r, x, route, True)
    if route in ('browser',):
        if L6l[9] < 2: notes.append('R3: browser L10->2'); L6l[9] = 2
        if L6l[6] < 2: notes.append('R3: browser L7->2'); L6l[6] = 2
    free_cost = ''
    if slug in SOC6:
        free_cost = 'Followr CSV + James upload ~40 min/mo x $0.50 = ~$20/mo EST (CTO); tool ~$0 Grok turns'
        if L6l[8] < 3: notes.append(f'R4: priced free route ~$20/mo, L9 {L6l[8]}->3'); L6l[8] = 3
    elif slug in D: free_cost = D[slug][7]
    else: free_cost = r['h12_36_vs_cheapest_alt'][:160]
    # v5 numeric (reference): hand-set uses backtest v5_score; rubric uses W5 + v5 rules
    if slug in S22: v5s = float(S22[slug]['v5_score'])
    else:
        L = list(L5l)
        if role == 'operator' and L[5] < 3:
            for i in (2, 3, 4): L[i] = min(L[i], 2)
        if fw: L[8] = min(L[8], 1)
        v5s = total(L, W5, False)
    v6s = total(L6l, W6, skip36); g = grade(v6s)
    verdict = {'A': 'Buy', 'B': 'Watch', 'C': 'Skip'}[g]; why_v = [f'grade {g}']
    if not floor_ok(L6l, skip36): verdict = 'Skip'; why_v.append('floor rule: no lens >= 2 on L1/L2/L3/L5/L9')
    if route == 'none': verdict = 'Skip'; why_v.append('no bot route (G1)')
    elif route == 'browser' and verdict == 'Buy': verdict = 'Watch'; why_v.append('browser route unproven: Watch until a box-session run works')
    fw_pr = fw and not (slug in SOC6)
    if fw_pr and verdict == 'Buy': verdict = 'Watch'; why_v.append('R5 free-route cap: Watch')
    if fw_pr: notes.append('free/owned route within reach (R5: cap at Watch, not Skip)')
    # payback gate (separate columns)
    refund = r['refund_status']; nonref = 'non' in refund.lower()
    rule_m = '90 days (non-refundable)' if nonref else '12 months'
    if price == 0:
        gate = 'PASS ($0)'; pb = '$0'
    else:
        pb = 'none sourced'
        if slug in D and D[slug][6]: pb = f"none sourced (EST only: {D[slug][6]['payback']}, {D[slug][6]['unit']})"
        gate = 'FAIL: no sourced base-case saving' + ('' if not fw else '; free/owned route not ruled out')
    if verdict == 'Buy' and not gate.startswith('PASS'): verdict = 'Watch'; why_v.append('Buy-quality but payback gate fails')
    # deadline
    ed = et(x['end_date']) if x.get('end_date') else None
    if ed is None and x.get('radar_end'): ed = et(x['radar_end'])
    dl = fmt(ed) if ed else (D[slug][8] if slug in D else 'no end date in files')
    within7 = bool(ed and NOW <= ed < NOW + dt.timedelta(days=7))
    ended = bool(ed and ed < NOW) or x.get('has_ended') is True
    if ended and verdict != 'Skip': verdict = 'Skip'; why_v.append('end date already passed per files')
    if ended: dl = 'ENDED per files: ' + dl
    v5v = V5.get(slug, {}).get('verdict', '?')
    change = 'same' if v5v == verdict else f'{v5v} -> {verdict}'
    can = ('n/a: $0, claim only with James OK and a dated use' if price == 0 else
           'No: verdict ' + verdict if verdict != 'Buy' else 'No until Nov 1 CFO review (freeze sets buy date only)')
    rows.append(dict(
        slug=slug, name=r['name'], url=f'https://appsumo.com/products/{slug}/', plus_price=f'{price:.2f}', role=role,
        lens_source=src, route=route, route_basis=route_why,
        **{f'L{i+1}': L6l[i] for i in range(12)},
        v5_verdict_official=v5v, v5_reason=V5.get(slug, {}).get('reason', '')[:200],
        cbdo_reassess_verdict=r['verdict'], v5_score_ref=v5s, v5_grade_ref=grade(v5s),
        v6_score=v6s, grade=g, v6_score_if_over77_literal=(round(sum(L6l[i] / 5 * W6[i] for i in range(12) if not 2 <= i <= 5) / 77 * 100, 1) if skip36 else v6s), quality_call={'A': 'Buy-quality', 'B': 'Watch-quality', 'C': 'Skip'}[g],
        v6_verdict=verdict, verdict_basis='; '.join(why_v), change_vs_v5=change,
        change_reason='' if change == 'same' else f"score {v5s} (v5 ref) -> {v6s} (v6, grade {g}); " + ('; '.join(n for n in notes if not (verdict == 'Skip' and n.startswith('free/owned'))) or 'W6 weights (tech fit 14, demand 4) + R2 rescale of L3-L6') + ('; L3 new line ' + str(L6l[2]) + ' no longer scored (R2)' if skip36 and L6l[2] >= 3 else ''), rule_notes='; '.join(notes),
        can_spend_now=can,
        payback_base_sourced=pb, payback_rule=rule_m, refund_or_cancel=refund,
        free_owned_route_ruled_out='yes ($0 deal)' if price == 0 else ('no' if fw else 'n/a: none named'),
        payback_gate=gate, free_route_and_cost=free_cost,
        usd15_rule_info='pass' if price < 15 else 'info: >= $15, saves no verified $',
        nov1_freeze='n/a ($0)' if price == 0 else 'frozen: earliest Nov 1 CFO review',
        over_100_to_CEO='yes: CEO sign-off' if price > 100 else 'no',
        deadline_et=dl, deadline_iso=ed.isoformat() if ed else '', deadline_next_7_days='YES' if within7 else '',
        lapses_before_nov1_buy_date='YES' if (ed and NOW <= ed < dt.datetime(2026, 11, 1, tzinfo=ET)) else '',
        bots_that_gain=r['bots_that_gain'][:200],
        missing_piece=(D[slug][11] if slug in D else r['trigger_and_date'][:200]),
        why=NOTES.get(slug, ('', ''))[0] or r['upside_big_idea'][:200],
        argue_against=NOTES.get(slug, ('', ''))[1] or r['argue_against'][:200]))

order = {'Buy': 0, 'Watch': 1, 'Skip': 2}
rows.sort(key=lambda z: (order[z['v6_verdict']], -z['v6_score'], float(z['plus_price'])))
for i, z in enumerate(rows, 1): z['rank_v6'] = i
os.makedirs(os.path.dirname(OUT), exist_ok=True)
if os.path.exists(OUT):
    import shutil; shutil.copy(OUT, OUT + '.bak')
with open(OUT, 'w', newline='') as f:
    fn = ['rank_v6'] + [k for k in rows[0] if k != 'rank_v6']
    w = csv.DictWriter(f, fieldnames=fn); w.writeheader(); w.writerows(rows)
# calibration: rubric vs hand-set (v6 scale, same route)
mae = []
for slug, hand in calib:
    x = F.get(slug, {}); route, _ = route_of(slug, x); r = R[slug]
    Lr = rubric(r, x, route, True); sk = r['role'] in ('enabler', 'operator')
    mae.append(abs(total(Lr, W6, sk) - total(hand, W6, sk)))
from collections import Counter
print('wrote', OUT, len(rows))
print('v5 official', Counter(z['v5_verdict_official'] for z in rows), 'v6', Counter(z['v6_verdict'] for z in rows), 'grades', Counter(z['grade'] for z in rows))
print('rubric vs hand-set MAE on', len(mae), 'deals:', round(sum(mae) / len(mae), 1), 'pts')
