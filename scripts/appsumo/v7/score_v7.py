"""score_v7.py - PROPOSAL re-rank of all deals in the v6 master. Plain Python, deterministic, NO AI/model calls.
Run: python3 /workspace/appsumo/v7/score_v7.py
Reads only: reports/v6-master-scores.csv, deal-db/seen.json, deal-db/raw/*.json + deal-db/new/*/*.json (newest copy),
            deal-db/full-reassess/reassess_ALL.csv (CBDO hand review), deal-db/judgments.py (THEMES, ASSIGN, NOGO), capabilities.csv.
Writes:     reports/v7-proposal-2026-11-30.csv and v7/SUMMARY.md. Never touches the v6 master or live scripts.

v7 design (fixes the flaws in v7/DIAGNOSIS-2026-11-30.md):
 Quality = what the tool can do for the bots and what it can PRODUCE, over three horizons. Money is NOT in quality.
 Lenses 0-5 (deal-level where stored data allows):
  ROUTE    bot can drive it: api 5, api_higher (API/Zapier/Make/n8n in a tier or FAQ) 4, csv 3, browser 2, none 0
  PRODUCE  sellable/publishable assets it outputs (keyword classes below on name + overview + features + tags)
           = theme side-hustle judgment (0-2) + 1 if >=1 asset class + 1 if >=3 classes + 1 if API-class route. Consume-only courses 0.
  GAP      new capability vs owned stack: theme gap judgment + 1 (gap 0 still adds capacity/limits), max 5
  PASSIVE  theme passive judgment (0-5); route none caps 1
  PROOF    AppSumo market proof (replaces vendor age): base 2.5 + 3*(shrunk rating - 4.56) + 0.5*log10(reviews+1) [<=1.5]
           + 0.5 curated listing (select/original/plus_exclusive) + 0.5 tag customer-fave; 0 reviews = neutral 2.5
  RISK     refund window is the risk cap: >=60 days 5, 30 days 3, non-refundable 1, $0 5, unknown 2
  BREADTH  bots that gain (theme bots + CBDO/auto bots_that_gain): 0->0, 1->2, 2->3, 3->4, 4+->5
  REVIEWER CBDO potential_1to5 where a hand review exists (522 deals), weight 15%; absent -> not used (no 1-default)
 Horizons (0-100): H90 (0-90d)  = .45 ROUTE + .30 GAP + .25 RISK
                   H12 (6-12mo) = .40 PRODUCE + .35 PASSIVE + .25 GAP
                   H36 (2-3y)   = .35 PRODUCE + .40 PROOF + .25 BREADTH
 v7 = .30 H90 + .40 H12 + .30 H36  (x.85 + .15 REVIEWER when a CBDO review exists)
 Grade: Buy-quality >= 70, Watch-quality 50-69.9, else Skip (same cut points as v5/v6, so moves come from the lenses, not the goalposts).
 Theme confidence: theme from judgments.ASSIGN = full; a taxonomy theme with a high gap (automation_glue, image_api, rss_monitor,
  tts, image_edit) must be confirmed by deal text (CONFIRM regex) or GAP/PASSIVE/BREADTH go neutral (2/2.5/2.5); other theme from AppSumo taxonomy (keyword) = GAP/PASSIVE/BREADTH shrunk halfway to 2.5.
 Verdict caps (shown in verdict_basis):
  Skip: no bot route; gone from AppSumo browse / ended per files; NO-GO slug or NO-GO/consume-only theme
  Watch cap: browser-only route (unproven; and James's no-box rule); non-refundable paid deal (no risk cap);
             free/owned route ONLY when theme gap = 0 AND an owned tool sits in the theme AND PRODUCE <= 2
             one job, few tools: only the top 3 Buy-quality deals per theme keep Buy
 Budget fit (separate column, never changes the verdict): price, sourced payback (none -> CFO gate), refund-by date
  if bought today, CEO sign-off > $100. Budget Manager/CFO gate money separately.
 Runtime note (separate column, never changes the verdict): needs_local_runtime when the deal needs a
  desktop agent or local Chrome extension (e.g. ZeroWork, ChromePilot); empty otherwise. James t878u.
"""
import csv, datetime as dt, math, re, sys, collections as C
from common import *
from local_runtime import runtime_note as local_runtime_note
sys.path.insert(0, f'{A}/v6'); sys.argv = sys.argv[:1]
import score_new_v6 as S           # theme_of only (functions, main not run)
OUT = f'{A}/reports/v7-proposal-2026-11-30.csv'; SUMMARY = f'{A}/v7/SUMMARY.md'
TODAY = dt.date(2026, 11, 30)
PRIOR = 4.56
BUY, WATCH = 70, 50
PER_THEME = 3          # one job needs one tool plus a backup; more is a duplicate buy   # same A/B cut points as v5/v6
NOGO_THEMES = {'cold_email', 'lead_data', 'reviews', 'course', 'course_mkt', 'legal'}
CURATED = {'select', 'original', 'plus_exclusive'}
ASSET = {   # sellable / publishable outputs a bot can make (passive products, not client services)
 'ebook/book': r'\b(e-?books?|kdp|audiobooks?|books?)\b',
 'video': r'\b(videos?|shorts|reels|youtube|faceless)\b',
 'audio/voice': r'\b(podcasts?|voice ?overs?|text[- ]to[- ]speech|tts|music|songs?)\b',
 'images/design': r'\b(images?|graphics|illustrations?|logos?|art(work)?|print[- ]on[- ]demand|pod|mockups?|stickers?|printables?)\b',
 'site/store/app': r'\b(websites?|landing pages?|online stores?|storefronts?|directory|directories|web ?apps?|mobile apps?|no-code app|funnels?)\b',
 'course/membership': r'\b(online courses?|course builder|lms|memberships?|digital products?)\b',
 'content/seo': r'\b(blog posts?|articles?|seo content|programmatic|auto-?blog|newsletters?)\b',
 'templates/assets': r'\b(templates?|stock (photos?|footage|media)|fonts?|presets?)\b',
 'agent/chatbot': r'\b(ai agents?|chatbots?|gpts?|assistants?)\b'}
ASSET = {k: re.compile(v, re.I) for k, v in ASSET.items()}
# a taxonomy (keyword) theme that carries a high stack gap must be confirmed by the deal text, else it is treated as neutral
CONFIRM = {
 'automation_glue': r'\b(zapier|make\.com|n8n|integromat|pabbly|ipaas|connect (your |all your )?(apps|tools)|\d[\d,]*\+? (apps|integrations|connectors)|workflow automation|automate (your )?workflows?|triggers? and actions?|no-code automation|rpa|api integrations?)\b',
 'image_api': r'\b(image (generation )?api|render(ing)? api|api)\b',
 'rss_monitor': r'\b(monitor(ing)?|rss|change detection|track(s|ing)? changes)\b',
 'tts': r'\b(text[- ]to[- ]speech|tts|voice ?overs?|ai voices?)\b',
 'image_edit': r'\b(background remov\w*|upscal\w*|photo edit\w*|image edit\w*|retouch\w*)'}
CONFIRM = {k: re.compile(v, re.I) for k, v in CONFIRM.items()}

def txt(d, m):
    d = d or {}; a = d.get('attributes') or {}
    parts = [m['name'], str(d.get('overview_text') or '')[:1500], str(d.get('card_description') or ''),
             ' '.join(map(str, d.get('features') or [])), ' '.join(map(str, d.get('tags') or [])),
             ' '.join(str(v) for v in a.values())]
    return re.sub(r'<[^>]+>', ' ', ' '.join(parts))

def bots_list(m, T):
    b = [x.strip() for x in re.split(r'[;,]', m.get('bots_that_gain') or '') if x.strip() and 'none' not in x.lower()]
    return list(dict.fromkeys(b + list(T.get('bots') or [])))

def pct(x): return x / 5 * 100

def score(m, d, cb, seen, theme_override=None, ignore_owned=None):
    slug = m['slug']; price = float(m['plus_price'] or 0); route = m['route']
    th = theme_override or m.get('theme') or (J.ASSIGN[slug][0] if slug in J.ASSIGN else S.theme_of(slug, d, seen)[0])
    T = J.THEMES.get(th, J.THEMES['personal'])
    owned = [o for o in T['owned'] if not o.lower().startswith('none') and not (ignore_owned and ignore_owned.lower() in o.lower())]
    api = route in ('api', 'api_higher')
    L = {}
    L['ROUTE'] = {'api': 5, 'api_higher': 4, 'csv': 3, 'browser': 2, 'none': 0}.get(route, 2)
    cls = [k for k, rx in ASSET.items() if rx.search(txt(d, m))]
    L['PRODUCE'] = 0 if th in ('course', 'course_mkt') else min(5, T['sh'][0] + (1 if cls else 0) + (1 if len(cls) >= 3 else 0) + (1 if api else 0))
    # theme confidence: hand theme (judgments.ASSIGN) or CBDO-reviewed deal = full; taxonomy keyword theme = shrunk halfway to 2.5
    hand = slug in J.ASSIGN or bool(theme_override)   # CBDO rows without ASSIGN still have a taxonomy theme
    shrink = (lambda x: x) if hand else (lambda x: round((x + 2.5) / 2, 2))
    unconf = (not hand) and th in CONFIRM and not CONFIRM[th].search(m['name'] + ' ' + str((d or {}).get('overview_text') or '') + ' ' + ' '.join(map(str, (d or {}).get('features') or [])))   # not taxonomy text
    L['GAP'] = 2.0 if unconf else shrink(min(5, T['gap'][0] + 1))
    L['PASSIVE'] = (2.5 if unconf else shrink(T['passive'][0])) if route != 'none' else min(1, T['passive'][0])
    L['BREADTH_raw'] = None
    d = d or {}; n = int(d.get('review_count') or (seen or {}).get('reviews') or 0)
    rt = d.get('average_rating') or (seen or {}).get('rating'); rt = float(rt) if rt not in (None, '') else PRIOR
    shrunk = (rt * n + PRIOR * 5) / (n + 5)
    L['PROOF'] = round(max(0, min(5, 2.5 + 3 * (shrunk - PRIOR) + min(1.5, 0.5 * math.log10(n + 1))
                                  + (0.5 if d.get('listing_type') in CURATED else 0) + (0.5 if 'customer-fave' in (d.get('tags') or []) else 0))), 2)
    rf = m['refund_or_cancel'].lower(); rd = d.get('refundable_days')
    L['RISK'] = 5 if price == 0 else (1 if 'non' in rf or rd == 0 else 5 if ('60' in rf or '365' in rf or (rd or 0) >= 60) else 3 if ('30' in rf or (rd or 0) >= 30) else 2)
    nb = len(bots_list(m, T)); L.pop('BREADTH_raw'); L['BREADTH'] = 2.5 if unconf else shrink([0, 2, 3, 4][nb] if nb < 4 else 5)
    H90 = .45 * pct(L['ROUTE']) + .30 * pct(L['GAP']) + .25 * pct(L['RISK'])
    H12 = .40 * pct(L['PRODUCE']) + .35 * pct(L['PASSIVE']) + .25 * pct(L['GAP'])
    H36 = .35 * pct(L['PRODUCE']) + .40 * pct(L['PROOF']) + .25 * pct(L['BREADTH'])
    q = .30 * H90 + .40 * H12 + .30 * H36
    rev = cb.get('potential_1to5') if cb else ''
    if rev: q = .85 * q + .15 * pct(int(rev))
    q = round(q, 1)
    g = 'Buy-quality' if q >= BUY else 'Watch-quality' if q >= WATCH else 'Skip'
    v = {'Buy-quality': 'Buy', 'Watch-quality': 'Watch', 'Skip': 'Skip'}[g]; why = [f'v7 {q} ({g})']
    gone = (seen or {}).get('status') == 'gone'
    ended = gone or d.get('has_ended') is True or 'ended' in m['verdict_basis'] or 'end date already passed' in m['verdict_basis'] or m['deadline_et'].startswith('ENDED')
    nogo = slug in J.NOGO or th in NOGO_THEMES
    if route == 'none': v = 'Skip'; why.append('no bot route')
    if ended: v = 'Skip'; why.append('gone/ended on AppSumo' + (f" (last seen {(seen or {}).get('last_seen')})" if gone else ''))
    if nogo: v = 'Skip'; why.append(f'NO-GO / consume-only ({th})')
    # runtime_note: separate column, never changes the verdict (James t878u)
    rn = local_runtime_note(slug, m.get('name') or '', txt(d, m))
    free_cap = T['gap'][0] == 0 and bool(owned) and L['PRODUCE'] <= 2
    for cond, lab in ((route == 'browser', 'browser-only route unproven'), (L['RISK'] == 1, 'non-refundable: no risk cap'),
                      (free_cap, 'owned tool already covers the job and it builds nothing new')):
        if cond and v == 'Buy': v = 'Watch'; why.append('Watch cap: ' + lab)
    # budget fit: separate, never changes the verdict
    if price == 0: bf = 'PASS: $0'
    else:
        refund_by = (TODAY + dt.timedelta(days=rd if isinstance(rd, int) and rd > 0 else 60)).strftime('%b %-d %Y') if L['RISK'] >= 3 else None
        bf = f"CFO GATE: ${price:.2f}; no sourced payback (unsourced income)" + (f"; risk capped by refund to {refund_by} if bought today" if refund_by else '; NO refund window') + ('; >$100 CEO sign-off' if price > 100 else '')
    return dict(unconf=unconf, hand=hand, slug=slug, theme=th, cls=cls, owned=owned, L=L, H90=round(H90, 1), H12=round(H12, 1), H36=round(H36, 1), q=q, grade=g, v=v, why=why,
                bf=bf, runtime_note=rn, n=n, rt=d.get('average_rating') or (seen or {}).get('rating') or '', listing=d.get('listing_type', ''), T=T, bots=bots_list(m, T))

def main():
    M = load_master(); D = load_deals(); CB = load_cbdo(); SEEN = load_seen()
    rows = []
    for m in M:
        z = score(m, D.get(m['slug']), CB.get(m['slug']), SEEN.get(m['slug'])); z['m'] = m; rows.append(z)
    # one job, few tools: within a theme only the top PER_THEME Buy-quality deals keep Buy (score desc, then cheaper)
    byth = C.defaultdict(list)
    for z in rows:
        if z['v'] == 'Buy': byth[z['theme']].append(z)
    for th, zs in byth.items():
        zs.sort(key=lambda z: (-z['q'], float(z['m']['plus_price'])))
        for z in zs[PER_THEME:]:
            z['v'] = 'Watch'; z['why'].append('Watch cap: same job (' + th + ') as higher-ranked ' + ', '.join(y['m']['name'].strip() for y in zs[:PER_THEME]))
    order = {'Buy': 0, 'Watch': 1, 'Skip': 2}
    rows.sort(key=lambda z: (order[z['v']], -z['q'], float(z['m']['plus_price'])))
    v6rank = {m['slug']: int(m['rank_v6']) for m in M}
    with open(OUT, 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['rank_v7', 'rank_v6', 'rank_move', 'slug', 'name', 'url', 'plus_price', 'v7_verdict', 'v7_score', 'v7_grade', 'verdict_basis',
                    'v6_verdict', 'v6_score', 'H90_0_90d', 'H12_6_12mo', 'H36_2_3y', 'ROUTE', 'PRODUCE', 'GAP', 'PASSIVE', 'PROOF', 'RISK', 'BREADTH',
                    'cbdo_potential', 'route', 'theme', 'theme_confidence', 'asset_classes', 'appsumo_reviews', 'appsumo_rating', 'listing_type', 'budget_fit', 'runtime_note',
                    'bots_that_gain', 'side_hustle_angle', 'owned_in_theme', 'deadline_et'])
        for i, z in enumerate(rows, 1):
            m = z['m']; z['rank'] = i; cb = CB.get(m['slug'], {})
            angle = (cb.get('upside_big_idea') or '')[:220] or z['T']['sh'][1][:220]
            z['angle'] = angle
            w.writerow([i, v6rank[m['slug']], v6rank[m['slug']] - i, m['slug'], m['name'], m['url'], m['plus_price'], z['v'], z['q'], z['grade'], '; '.join(z['why']),
                        m['v6_verdict'], m['v6_score'], z['H90'], z['H12'], z['H36'], *[z['L'][k] for k in ('ROUTE', 'PRODUCE', 'GAP', 'PASSIVE', 'PROOF', 'RISK', 'BREADTH')],
                        cb.get('potential_1to5', ''), m['route'], z['theme'], ('hand (ASSIGN)' if z['hand'] else 'taxonomy, NOT confirmed by text -> neutral' if z['unconf'] else 'taxonomy (shrunk)'), '|'.join(z['cls']), z['n'], z['rt'], z['listing'], z['bf'], z.get('runtime_note') or '',
                        '; '.join(z['bots']), angle, '; '.join(z['owned']), m['deadline_et']])
    return rows, M, D

if __name__ == '__main__':
    rows, M, D = main()
    print(C.Counter(z['v'] for z in rows), C.Counter(z['grade'] for z in rows))
    for z in rows[:25]: print(z['rank'], z['m']['name'][:30], z['m']['plus_price'], z['q'], z['v'], z['L'], z['theme'], z['m']['route'], z['n'], z['rt'], z['why'][1:])
