#!/usr/bin/env python3
"""score_new_v6.py - auto v6 score for every AppSumo deal not yet in the running master. Plain Python, NO model calls.
Run:  python3 /workspace/appsumo/v6/score_new_v6.py            (quiet: prints NO NEW SCORES when nothing to do)
      python3 /workspace/appsumo/v6/score_new_v6.py --dry-run  (score and print, do not write the master)
Reads (never writes): rescore_v6.py (functions/constants only, loaded with ast so its 522-row writer never runs),
  score_v4.py (ENABLER/OPERATOR theme lists, role_of), judgments.py (THEMES owned/gap/passive/bots, manual ASSIGN),
  deal-db/seen.json, deal-db/new/<date>/<slug>.json (newest copy), full-reassess/reassess_ALL.csv + facts_*.jsonl (re-price only).
Writes: /workspace/appsumo/reports/v6-master-scores.csv (seeded once from rescore-v6-522-2026-10-30.csv; previous copy kept as .prev)
Rules: a deal is scored once (first_scored = date). It is re-scored only when entry price, Plus price or the tier list
  (seen.json, else deal json) differs from price_sig stored at scoring time. lens_source=auto for every row this script writes.
Auto mapping for deals with no CBDO row (keyword rules, documented, no judgment):
  theme  = judgments.ASSIGN[slug] if hand-assigned, else AppSumo taxonomy subcategory -> theme (SUB2THEME below)
  role   = score_v4.role_of(theme) (ENABLER / OPERATOR themes, else other); enabler/operator -> /81 rescale (R2)
  route  = rescore_v6.route_of on facts built from the deal json exactly like full-reassess/build_facts_A.py
  overlap= judgments.THEMES[theme]['owned'] (none if empty / 'none ...'); free/owned route -> R5 Watch cap
  potential_1to5 = 1, +1 if theme gap >= 2 and no owned overlap, +1 if theme passive >= 4 and API/Zapier route,
           forced 1 for NO-GO / course themes. (CBDO 522: 411 of 522 deals are potential 1.)
  refund = refundable_days on the deal page; deadline = deal-page dates.end_date (timer reason appended).
Prices, limits and reviews come only from the saved files; nothing is invented. Unknown -> 'not in files'.
"""
import ast, csv, datetime as dt, glob, json, os, re, shutil, sys
V6 = '/workspace/appsumo/v6'; DB = '/workspace/appsumo/deal-db'
SEED = '/workspace/appsumo/reports/rescore-v6-522-2026-10-30.csv'; SEED_DATE = '2026-10-30'
MASTER = os.environ.get('V6_MASTER', '/workspace/appsumo/reports/v6-master-scores.csv')

def load_defs(path, names, ns, funcs=None):
    """exec only imports, the named top-level assignments and all function defs of a script (no module-level side effects)."""
    tree = ast.parse(open(path).read(), path); keep = []
    for n in tree.body:
        if funcs is None and isinstance(n, (ast.Import, ast.ImportFrom)) and not (isinstance(n, ast.ImportFrom) and n.module in ('deals', 'top_notes')): keep.append(n)
        elif isinstance(n, ast.FunctionDef) and (funcs is None or n.name in funcs): keep.append(n)
        elif isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id in names for t in n.targets): keep.append(n)
    exec(compile(ast.Module(body=keep, type_ignores=[]), path, 'exec'), ns); return ns

sys.path.insert(0, DB)
RS = load_defs(f'{V6}/rescore_v6.py', {'ET', 'NOW', 'DB', 'W5', 'W6', 'SOC6', 'CTO_ROUTE', 'API_RE', 'NOAPI_RE', 'GLUE_RE', 'CSV_RE', 'NOSW_RE'}, {})
S4 = load_defs(f'{DB}/score_v4.py', {'ENABLER_THEMES', 'OPERATOR_THEMES', 'ROLE_OVERRIDE'}, {}, funcs={'role_of'})
sys.path.insert(0, DB); import judgments as J
ET, NOW, W6 = RS['ET'], RS['NOW'], RS['W6']
grade, total, route_of, rubric, floor_ok, et, fmt = (RS[k] for k in ('grade', 'total', 'route_of', 'rubric', 'floor_ok', 'et', 'fmt'))
TODAY = NOW.strftime('%Y-%m-%d')

SUB2THEME = {
 'community-platforms': 'community', 'virtual-events': 'community', 'lms-course-builders': 'course_platform',
 'apis-integrations': 'automation_glue', 'no-code-automation': 'automation_glue', 'workflow-automation': 'automation_glue',
 'dev-utilities': 'dev', 'development-tools': 'dev', 'web-scraping': 'rpa_scrape', 'ai-agents': 'ai_agent',
 'app-directory-builders': 'landing_store', 'website-builders': 'landing_store', 'web-builders': 'landing_store',
 'online-stores': 'landing_store', 'shopify-tools': 'landing_store', 'wordpress': 'wp_plugin', 'hosting': 'hosting',
 'form-builders': 'forms', 'lead-capture-forms': 'forms', 'survey-software': 'forms',
 'cookie-consent': 'security', 'password-management': 'security', 'vpn-privacy': 'security',
 'seo': 'seo', 'geo-ai-search-optimization': 'seo', 'website-analytics': 'analytics',
 'chatbots': 'chatbot', 'customer-support': 'support', 'helpdesk': 'support', 'live-chat': 'support', 'customer-onboarding': 'support',
 'whatsapp-messaging': 'sms', 'sms-marketing': 'sms', 'email-marketing': 'email_mkt',
 'feedback-management': 'reviews', 'feedback-reviews': 'reviews', 'social-proof': 'reviews',
 'ai-writing-copywriting': 'ai_writing', 'content-strategy': 'ai_writing', 'blogging': 'autoblog', 'books': 'books',
 'lead-generation': 'lead_data', 'cold-email': 'cold_email', 'sales-outreach': 'cold_email',
 'paid-ads-retargeting': 'ads', 'influencer-ugc': 'influencer', 'scheduling': 'social_sched',
 'social-media-management': 'social_sched', 'social-media': 'social_sched', 'visual-design': 'design_tool',
 'remote-collaboration': 'pm', 'project-management': 'pm', 'task-management': 'pm', 'client-management': 'pm', 'crm': 'pm',
 'ai-voice': 'tts', 'music-audio': 'music', 'branding': 'design_tool', 'design-tools': 'design_tool',
 'digital-asset-management': 'design_assets', 'templates-fonts': 'templates_canva', 'ai-photos': 'image_gen',
 'photo-editing': 'image_edit', 'stock-photos': 'stock_media', 'ai-video': 'video', 'video': 'video', 'video-editing': 'video',
 'video-hosting': 'video_host', 'screen-recording': 'video_util', 'business-courses': 'course_mkt', 'skills-learning': 'course',
 'calendar-scheduling': 'scheduling', 'calendars': 'scheduling', 'scheduling-bookings': 'scheduling',
 'e-signatures-legal': 'esign', 'hr-resumes': 'hr', 'pdf-editor': 'pdf', 'accounting': 'invoicing', 'invoicing': 'invoicing',
 'investing-crypto': 'trading', 'personal-finance': 'personal', 'ai-notetakers': 'transcribe', 'voice-dictation': 'transcribe',
 'data-reporting': 'sheets_ai', 'email-inbox-management': 'ai_inbox', 'productivity': 'personal', 'tab-management': 'personal'}
CAT2THEME = {'paid-ads': 'ads', 'social-media': 'social_sched', 'seo-analytics': 'seo', 'video': 'video', 'developer-tools': 'dev'}
NOGO_OR_COURSE = {'cold_email', 'lead_data', 'reviews', 'course', 'course_mkt', 'legal'}
FAQ_API = re.compile(r'\b(api|mcp|webhook|zapier|make\.com|n8n|pabbly|integromat)\b', re.I)
def clean(s): return re.sub(r'<[^>]+>', '', str(s or '')).replace('\u2014', '-').replace('\u2013', '-')

def theme_of(slug, d, seen):
    if slug in J.ASSIGN: return J.ASSIGN[slug][0], 'judgments.ASSIGN (hand)'
    t = (d or {}).get('taxonomy') or {}; sub = t.get('subcategory') or (seen or {}).get('subcategory') or ''; cat = t.get('category') or ''
    if sub == 'hosting' and cat == 'video': return 'video_host', 'taxonomy video/hosting'
    if sub == 'marketing-management' or sub not in SUB2THEME:
        if cat in CAT2THEME: return CAT2THEME[cat], f'taxonomy category {cat}'
        return 'personal', f'taxonomy {cat}/{sub} unmapped -> personal (other)'
    return SUB2THEME[sub], f'taxonomy subcategory {sub}'

def facts(slug, d, s):
    """facts dict in the shape rescore_v6 expects (same fields as full-reassess/build_facts_A.py)."""
    d = d or {}; s = s or {}; a = d.get('attributes') or {}; dates = d.get('dates') or {}
    x = dict(slug=slug, name=d.get('name') or s.get('name', slug), taxonomy=d.get('taxonomy') or {'subcategory': s.get('subcategory', '')},
             tiers=[{'n': p.get('name'), 'price': p.get('price'), 'plus': p.get('is_plus_tier'),
                     'limits': [clean(v) for v in (p.get('limits') or p.get('features') or [])][:14],
                     'flags': [k for k, v in (p.get('flags') or {}).items() if v]} for p in d.get('plans') or []],
             flags=d.get('flags_any_text') or {}, integrations=a.get('integrations') or [], overview=clean(d.get('overview_text'))[:700],
             faq_api=[clean(q.get('q', '')) + ' => ' + clean(q.get('a', ''))[:220] for q in (d.get('faqs') or []) if FAQ_API.search(str(q))][:4],
             end_date=dates.get('end_date') or s.get('end_date'), has_ended=d.get('has_ended'),
             timer=((dates.get('timer_reason') or {}).get('reason') or ''))
    return x

def sig(slug, d, s):
    if s: return f"{s.get('price')}|{s.get('plus_price')}|" + ';'.join(f'{n}={p}' for n, p in (s.get('tiers') or []))
    if d: return f"{d.get('price')}||" + ';'.join(f"{p.get('name')}={p.get('price')}" for p in d.get('plans') or [])
    return ''

def auto_row(slug, d, s, cbdo=None, F=None):
    """One v6 row. cbdo = reassess_ALL row (re-price of a 522 deal) or None (new deal, keyword mapping)."""
    s = s or {}; x = facts(slug, d, s)
    if cbdo is not None and F and slug in F and not d: x = dict(F[slug])
    entry = s.get('price', (d or {}).get('price')); plus = s.get('plus_price')
    price = float(plus if plus not in (None, '') else entry or 0)
    th, th_why = theme_of(slug, d, s); T = J.THEMES.get(th, J.THEMES['personal'])
    route, route_why = route_of(slug, x)
    if cbdo is not None:
        r = dict(cbdo); r['plus_price'] = f'{price:.2f}'; src = 'auto (CBDO fields, re-priced)'; role = r['role']
    else:
        role0 = S4['role_of'](slug, th)[0].lower(); role = role0 if role0 in ('enabler', 'operator') else 'other'
        owned = [o for o in T['owned'] if not o.lower().startswith('none')]
        rd = (d or {}).get('refundable_days')
        refund = 'Free ($0)' if price == 0 else (f'{rd}-day refund (deal page)' if rd else ('non-refundable (deal page)' if rd == 0 else 'refund not in files'))
        api = route in ('api', 'api_higher')
        p = 1 if th in NOGO_OR_COURSE else min(5, 1 + (1 if (T['gap'][0] >= 2 and not owned) else 0) + (1 if (T['passive'][0] >= 4 and api) else 0))
        r = dict(slug=slug, name=x['name'], plus_price=f'{price:.2f}', role=role, potential_1to5=str(p),
                 owned_overlap=('owned: ' + ', '.join(owned)) if owned else 'none (theme has no owned tool)',
                 h12_36_vs_cheapest_alt='', refund_status=refund, bots_that_gain=', '.join(T['bots']) or 'none named in theme',
                 trigger_and_date='', upside_big_idea='', argue_against='', verdict='')
        src = 'auto'
    skip36 = role in ('enabler', 'operator')
    L = rubric(r, x, route, True); notes = []
    if route == 'browser':
        if L[9] < 2: notes.append('R3: browser L10->2'); L[9] = 2
        if L[6] < 2: notes.append('R3: browser L7->2'); L[6] = 2
    fw = (not r['owned_overlap'].lower().startswith('none')) or ('$0' in r['h12_36_vs_cheapest_alt'])
    free_cost = r['h12_36_vs_cheapest_alt'][:160] if cbdo is not None else ('owned route: ' + r['owned_overlap'][7:] if fw else 'no free route priced in files')
    if slug in RS['SOC6']:
        free_cost = 'Followr CSV + James upload ~40 min/mo x $0.50 = ~$20/mo EST (CTO); tool ~$0 Grok turns'
        if L[8] < 3: notes.append(f'R4: priced free route ~$20/mo, L9 {L[8]}->3'); L[8] = 3
    v6s = total(L, W6, skip36); g = grade(v6s)
    verdict = {'A': 'Buy', 'B': 'Watch', 'C': 'Skip'}[g]; why_v = [f'grade {g}']
    if not floor_ok(L, skip36): verdict = 'Skip'; why_v.append('floor rule: no lens >= 2 on L1/L2/L3/L5/L9')
    if route == 'none': verdict = 'Skip'; why_v.append('no bot route (G1)')
    elif route == 'browser' and verdict == 'Buy': verdict = 'Watch'; why_v.append('browser route unproven: Watch until a box-session run works')
    fw_pr = fw and slug not in RS['SOC6']
    if fw_pr and verdict == 'Buy': verdict = 'Watch'; why_v.append('R5 free-route cap: Watch')
    if fw_pr: notes.append('free/owned route within reach (R5: cap at Watch, not Skip)')
    refund = r['refund_status']; nonref = 'non' in refund.lower()
    if price == 0: gate, pb = 'PASS ($0)', '$0'
    else: pb = 'none sourced'; gate = 'FAIL: no sourced base-case saving' + ('' if not fw else '; free/owned route not ruled out')
    if verdict == 'Buy' and not gate.startswith('PASS'): verdict = 'Watch'; why_v.append('Buy-quality but payback gate fails')
    ed = et(x['end_date']) if x.get('end_date') else None
    dl = fmt(ed) if ed else 'no end date in files'
    if ed and x.get('timer'): dl += f" (page timer: {x['timer']})"
    within7 = bool(ed and NOW <= ed < NOW + dt.timedelta(days=7)); ended = bool(ed and ed < NOW) or x.get('has_ended') is True
    if ended and verdict != 'Skip': verdict = 'Skip'; why_v.append('end date already passed per files')
    if ended: dl = 'ENDED per files: ' + dl
    can = ('n/a: $0, claim only with James OK and a dated use' if price == 0 else
           'No: verdict ' + verdict if verdict != 'Buy' else 'No until Nov 1 CFO review (freeze sets buy date only)')
    miss = r['trigger_and_date'][:200] if cbdo is not None else (
        f'auto-scored only (no CBDO review): needs a sourced saving to pass payback gate; route {route} ({route_why})' + ('; owned overlap to rule out' if fw else ''))
    return dict(slug=slug, name=x['name'].strip(), url=f'https://appsumo.com/products/{slug}/', plus_price=f'{price:.2f}', role=role,
        lens_source=src, route=route, route_basis=route_why, **{f'L{i+1}': L[i] for i in range(12)},
        v5_verdict_official='', v5_reason='', cbdo_reassess_verdict=r.get('verdict', ''), v5_score_ref='', v5_grade_ref='',
        v6_score=v6s, grade=g, v6_score_if_over77_literal=(round(sum(L[i] / 5 * W6[i] for i in range(12) if not 2 <= i <= 5) / 77 * 100, 1) if skip36 else v6s),
        quality_call={'A': 'Buy-quality', 'B': 'Watch-quality', 'C': 'Skip'}[g], v6_verdict=verdict, verdict_basis='; '.join(why_v),
        change_vs_v5='n/a (not in v5)' if cbdo is None else '', change_reason='', rule_notes='; '.join(notes), can_spend_now=can,
        payback_base_sourced=pb, payback_rule='90 days (non-refundable)' if nonref else '12 months', refund_or_cancel=refund,
        free_owned_route_ruled_out='yes ($0 deal)' if price == 0 else ('no' if fw else 'n/a: none named'), payback_gate=gate,
        free_route_and_cost=free_cost, usd15_rule_info='pass' if price < 15 else 'info: >= $15, saves no verified $',
        nov1_freeze='n/a ($0)' if price == 0 else 'frozen: earliest Nov 1 CFO review', over_100_to_CEO='yes: CEO sign-off' if price > 100 else 'no',
        deadline_et=dl, deadline_iso=ed.isoformat() if ed else '', deadline_next_7_days='YES' if within7 else '',
        lapses_before_nov1_buy_date='YES' if (ed and NOW <= ed < dt.datetime(2026, 11, 1, tzinfo=ET)) else '',
        bots_that_gain=r['bots_that_gain'][:200], missing_piece=miss,
        why=(r['upside_big_idea'][:200] if cbdo is not None else 'page overview: ' + x['overview'][:170]),
        argue_against=(r['argue_against'][:200] if cbdo is not None else ('owned overlap: ' + r['owned_overlap'] if fw else 'auto row: no reviewer argument yet')),
        theme=th, theme_basis=th_why, entry_price='' if entry is None else f'{float(entry):.2f}')

def reprice(old, d, s):
    """Price/tier change on a scored deal: v6 lenses do not depend on the amount (only on $0 vs paid), so keep the row's
    lenses, score, grade, verdict and lens_source (hand-set lenses stay hand-set) and recompute every price-dependent column."""
    s = s or {}; entry = s.get('price', (d or {}).get('price')); plus = s.get('plus_price')
    price = float(plus if plus not in (None, '') else entry or 0); was = float(old['plus_price'] or 0)
    if (price == 0) != (was == 0): return None
    x = facts(old['slug'], d, s); ed = et(x['end_date']) if x.get('end_date') else None
    ended = bool(ed and ed < NOW) or x.get('has_ended') is True
    if 'end date already passed' in (old.get('verdict_basis') or '') and not ended: return None   # relaunched: full re-score
    z = dict(old); dl = fmt(ed) if ed else 'no end date in files'
    if ed and x.get('timer'): dl += f" (page timer: {x['timer']})"
    if ended: dl = 'ENDED per files: ' + dl
    z.update(deadline_et=dl, deadline_iso=ed.isoformat() if ed else '', deadline_next_7_days='YES' if (ed and NOW <= ed < NOW + dt.timedelta(days=7)) else '',
             lapses_before_nov1_buy_date='YES' if (ed and NOW <= ed < dt.datetime(2026, 11, 1, tzinfo=ET)) else '')
    if ended and z['v6_verdict'] != 'Skip':
        z.update(v6_verdict='Skip', can_spend_now='No: verdict Skip', verdict_basis=z['verdict_basis'] + '; end date already passed per files')
    z.update(plus_price=f'{price:.2f}', entry_price='' if entry is None else f'{float(entry):.2f}',
             usd15_rule_info='pass' if price < 15 else 'info: >= $15, saves no verified $',
             over_100_to_CEO='yes: CEO sign-off' if price > 100 else 'no',
             rule_notes=(old.get('rule_notes') or '') + f'; re-priced ${was:.2f}->${price:.2f} on {TODAY} (lenses kept)')
    return z

EXTRA = ['first_scored', 'last_scored', 'price_sig', 'theme', 'theme_basis', 'entry_price', 'score_event']
def main():
    dry = '--dry-run' in sys.argv
    seen = json.load(open(f'{DB}/seen.json')).get('deals', {})
    latest = {}
    for p in sorted(glob.glob(f'{DB}/new/*/*.json')):          # sorted by date dir: last wins = newest copy
        latest[os.path.basename(p)[:-5]] = p
    if os.path.exists(MASTER):
        rows = list(csv.DictReader(open(MASTER))); fields = list(rows[0].keys()) if rows else []
    else:
        rows = list(csv.DictReader(open(SEED))); fields = list(rows[0].keys()) + EXTRA
        for z in rows:
            sz = seen.get(z['slug']) or {}; ps = sig(z['slug'], None, sz)
            if sz.get('plus_price') is not None and abs(float(z['plus_price']) - float(sz['plus_price'])) > 0.01:
                ps = f"seed v6 csv Plus ${z['plus_price']} (seen.json now ${sz['plus_price']})"   # price moved since the 522 rescore -> re-score now
            z.update(first_scored=SEED_DATE, last_scored=SEED_DATE, price_sig=ps,
                     theme='', theme_basis='', entry_price='', score_event='seed: rescore-v6-522-2026-10-30.csv')
    M = {z['slug']: z for z in rows}
    R = F = None; out = []; changed = not os.path.exists(MASTER)
    for slug in sorted(set(seen) | set(latest)):
        s = seen.get(slug); d = None
        if slug in latest:
            try: d = json.load(open(latest[slug]))
            except Exception: d = None
        cur = sig(slug, d, s)
        old = M.get(slug)
        if old is not None:
            if not old.get('price_sig'): old['price_sig'] = cur; changed = changed or bool(cur); continue
            if old['price_sig'] == cur: continue
            if R is None:
                R = {}; F = {}
                # AW-14 (Dec 10 2026): the facts_*.jsonl and reassess_ALL.csv seeds are box-only extras and were not on the
                # appsumo-data branch, so this block raised FileNotFoundError and aborted the whole run (no new deal scored
                # since Dec 1). They only matter for deals that have no saved page json; if a seed is missing, skip it.
                try: R = {r['slug']: r for r in csv.DictReader(open(f'{DB}/full-reassess/reassess_ALL.csv'))}
                except OSError as ex: print(f'WARN score_new_v6: reassess_ALL.csv unavailable ({ex.__class__.__name__}); continuing', file=sys.stderr)
                for fn in ('facts_A.jsonl', 'facts_B.jsonl'):
                    try:
                        for l in open(f'{DB}/full-reassess/{fn}'): x = json.loads(l); F[x['slug']] = x
                    except OSError as ex: print(f'WARN score_new_v6: {fn} unavailable ({ex.__class__.__name__}); continuing', file=sys.stderr)
            try:
                z = reprice(old, d, s)
                if z is None: z = auto_row(slug, d, s, R.get(slug), F)   # crossed $0: lenses/gates depend on it, full re-score
            except Exception as ex:   # one bad deal must never stop every other deal from being scored
                print(f'WARN score_new_v6: could not re-score {slug}: {ex!r}', file=sys.stderr); continue
            event = f"RESCORED price/tier change: {old['price_sig']} -> {cur}"
            z.update(first_scored=old.get('first_scored', ''), last_scored=TODAY)
        else:
            try: z = auto_row(slug, d, s)
            except Exception as ex:
                print(f'WARN score_new_v6: could not score {slug}: {ex!r}', file=sys.stderr); continue
            event = 'NEW auto score'; z.update(first_scored=TODAY, last_scored=TODAY)
        z.update(price_sig=cur, score_event=event); M[slug] = z; changed = True
        out.append(f"{'RESCORED' if old else 'SCORED'} {z['name']} | ${z['plus_price']} Plus (entry ${z['entry_price'] or '?'}) | v6 {z['v6_score']} "
                   f"| grade {z['grade']} | {z['v6_verdict']} | can-spend-now: {z['can_spend_now']} | deadline: {z['deadline_et']}")
    if not out:
        if changed and not dry: write(M, fields)
        print('NO NEW SCORES'); return
    if not dry: write(M, fields)
    for o in out: print(o)

def write(M, fields):
    order = {'Buy': 0, 'Watch': 1, 'Skip': 2}
    rows = sorted(M.values(), key=lambda z: (order[z['v6_verdict']], -float(z['v6_score']), float(z['plus_price'])))
    for i, z in enumerate(rows, 1): z['rank_v6'] = i
    for z in rows:
        for k in z:
            if k not in fields: fields.append(k)
    if os.path.exists(MASTER): shutil.copy(MASTER, MASTER + '.prev')
    tmp = MASTER + '.tmp'
    with open(tmp, 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=fields, restval=''); w.writeheader(); w.writerows(rows)
    os.replace(tmp, MASTER)

if __name__ == '__main__': main()
