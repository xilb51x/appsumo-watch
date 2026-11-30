"""Builds v7/SUMMARY.md from reports/v7-proposal-2026-11-30.csv. Plain Python, no AI calls. Run after score_v7.py."""
import csv, collections as C, statistics as st, re
from common import *
import score_v7 as V
rows, M, D = V.main()
R = list(csv.DictReader(open(V.OUT)))
U = load_owned_usefulness(); SEEN = load_seen()
cnt = C.Counter(r['v7_verdict'] for r in R); g = C.Counter(r['v7_grade'] for r in R)
o = []; p = o.append
p('# AppSumo scoring v7 PROPOSAL (Nov 30 2026, ET) - not live\n')
p('Proposal only. v6 master and live scripts untouched. Scripts: /workspace/appsumo/v7/score_v7.py (model), diagnose.py (v6 diagnosis), make_summary.py. '
  'Full table: /workspace/appsumo/reports/v7-proposal-2026-11-30.csv. Diagnosis numbers: /workspace/appsumo/v7/DIAGNOSIS-2026-11-30.md. No AI calls; prices, reviews and ratings only from stored deal files.\n')
p('## Counts (1,029 deals)')
p(f"- v6: 0 Buy / 32 Watch / 997 Skip")
p(f"- v7: {cnt['Buy']} Buy / {cnt['Watch']} Watch / {cnt['Skip']} Skip  (quality grades: {g['Buy-quality']} Buy-quality, {g['Watch-quality']} Watch-quality, {g['Skip']} below 50)")
caps = C.Counter()
for r in R:
    for part in r['verdict_basis'].split('; ')[1:]:
        caps[re.sub(r' \(.*', '', part.split(' as higher')[0])] += 1
p('- Caps/overrides applied (rows): ' + '; '.join(f'{k}: {v}' for k, v in caps.most_common()))
tr = C.Counter((r['v6_verdict'], r['v7_verdict']) for r in R)
p('- v6 -> v7 verdict moves: ' + ', '.join(f'{a}->{b}: {n}' for (a, b), n in sorted(tr.items())))
new = [r for r in R if r['slug'] in {m['slug'] for m in M if m.get('first_scored') == '2026-11-30'}]
p(f"- Watch is wide: {sum(r['v7_verdict']=='Watch' and float(r['v7_score'])>=60 for r in R)} Watch rows score 60+ (priority Watch); the rest are 50-59.")
p(f"- Today's catch-up deals (first scored Nov 30): {len(new)}; v7 {dict(C.Counter(r['v7_verdict'] for r in new))}")
buy = [r for r in R if r['v7_verdict'] == 'Buy']
p(f"- Budget fit: all {len(buy)} Buy rows are paid and have NO sourced payback -> every one still needs the CFO/Budget Manager gate. Sum of Plus prices if all bought: ${sum(float(r['plus_price']) for r in buy):.2f}. Each is risk-capped by AppSumo's 60-day refund.\n")
p('## Top 15 (v7 rank)')
p('| # | Deal | Plus $ | v7 | Verdict | 0-90d / 6-12mo / 2-3y | AppSumo proof | Why | Bots / side-hustle angle | Budget fit | Deadline |')
p('|---|---|---|---|---|---|---|---|---|---|---|')
Z = {z['slug']: z for z in rows}
for r in R[:15]:
    z = Z[r['slug']]; T = z['T']
    why = [f"route {r['route']} (ROUTE {r['ROUTE']})", f"produces: {r['asset_classes'].replace('|', ', ') or 'no asset class matched'} (PRODUCE {r['PRODUCE']})",
           f"stack gap {r['GAP']} [{r['theme']}, {r['theme_confidence']}]: {T['gap'][1][:90]}"]
    proof = f"{r['appsumo_reviews']} reviews" + (f", {r['appsumo_rating']}" if r['appsumo_rating'] else '') + (f", {r['listing_type']}" if r['listing_type'] else '')
    cap = '; '.join(r['verdict_basis'].split('; ')[1:])
    p(f"| {r['rank_v7']} | [{r['name'].strip()}]({r['url']}) | {r['plus_price']} | {r['v7_score']} | {r['v7_verdict']}{' ('+cap+')' if cap else ''} | {r['H90_0_90d']} / {r['H12_6_12mo']} / {r['H36_2_3y']} | {proof} | "
      + '; '.join(why).replace('|', '/') + f" | {r['bots_that_gain'][:90]}. {r['side_hustle_angle'][:150].replace('|', '/')} | {r['budget_fit'].replace('|','/')} | {r['deadline_et'][:40]} |")
p('\n## Moved most')
up = sorted(R, key=lambda r: -int(r['rank_move']))[:10]; dn = sorted(R, key=lambda r: int(r['rank_move']))[:10]
p('Up (v6 rank -> v7 rank): ' + '; '.join(f"{r['name'].strip()} {r['rank_v6']}->{r['rank_v7']} ({r['v6_verdict']}->{r['v7_verdict']}, {r['v6_score']}->{r['v7_score']})" for r in up))
p('\nDown: ' + '; '.join(f"{r['name'].strip()} {r['rank_v6']}->{r['rank_v7']} ({r['v6_verdict']}->{r['v7_verdict']}; {'; '.join(r['verdict_basis'].split('; ')[1:]) or 'lower lenses'})" for r in dn))
flips = [r for r in R if r['v6_verdict'] == 'Skip' and r['v7_verdict'] == 'Buy']
p('\nSkip -> Buy: ' + (', '.join(f"{r['name'].strip()} ({r['v6_score']}->{r['v7_score']})" for r in flips) or 'none'))
w2s = [r for r in R if r['v6_verdict'] == 'Watch' and r['v7_verdict'] == 'Skip']
p('Watch -> Skip: ' + (', '.join(f"{r['name'].strip()} ({'; '.join(r['verdict_basis'].split('; ')[1:]) or r['v7_score']})" for r in w2s) or 'none'))
p('\n## Checks against reality')
S2 = [r for r in R if r['slug'] in D]
def sp(col, k): return spearman([float(r[col]) for r in S2], [float(D[r['slug']].get(k) or 0) for r in S2])
p(f"- Spearman vs AppSumo review_count: v6 {sp('v6_score','review_count')}, v7 {sp('v7_score','review_count')}; vs current_purchases: v6 {sp('v6_score','current_purchases')}, v7 {sp('v7_score','current_purchases')}.")
noproof = [float(r['v7_score']) - .3 * .4 * float(r['PROOF']) / 5 * 100 * (.85 if r['cbdo_potential'] else 1) for r in S2]
p(f"  v7 with the PROOF lens removed (so the check is not circular): vs reviews {spearman(noproof, [float(D[r['slug']].get('review_count') or 0) for r in S2])}, vs purchases {spearman(noproof, [float(D[r['slug']].get('current_purchases') or 0) for r in S2])}.")
live = [r for r in S2 if not any(x in r['verdict_basis'] for x in ('NO-GO', 'gone', 'no bot route'))]
old = [r for r in live if int(D[r['slug']].get('review_count') or 0) >= 10]
def sp2(rs, col, k): return spearman([float(r[col]) for r in rs], [float(D[r['slug']].get(k) or 0) for r in rs])
p(f"- Live, non-NO-GO deals with >=10 AppSumo reviews (n={len(old)}): Spearman vs rating v6 {sp2(old,'v6_score','average_rating')} -> v7 {sp2(old,'v7_score','average_rating')}; vs review volume v6 {sp2(old,'v6_score','review_count')} -> v7 {sp2(old,'v7_score','review_count')}.")
p(f"  Across all live deals it stays ~0 (v7 {sp2(live,'v7_score','review_count')}) because {sum(int(D[r['slug']].get('review_count') or 0)==0 for r in live)} brand-new 0-review deals are scored neutral on proof by design, and many AppSumo best-sellers sit in themes James already owns (SEO, email, AI writing) or NO-GO themes (lead data, cold email).")
own = [(U[r['slug']][1], r) for r in R if r['slug'] in U and U[r['slug']][1] in ('High', 'Med', 'Low')]
for lvl in ('High', 'Med', 'Low'):
    gg = [r for u, r in own if u == lvl]
    p(f"- Owned tools James rates {lvl} (n={len(gg)}): v6 mean {round(st.mean(float(r['v6_score']) for r in gg),1)} (all Skip) -> v7 mean {round(st.mean(float(r['v7_score']) for r in gg),1)}; v7 grades {dict(C.Counter(r['v7_grade'] for r in gg))}")
p('  (Owned tools are judged as if re-buying, so their own theme still lists them as owned; Vocable AI, Notte and JoyQR are now gone from AppSumo, hence verdict Skip despite grade.)')
p('\n## What changed v6 -> v7 (proposal)')
for line in ['Money out of quality: cash/payback lens (15 pts, max 1 of 5 for every deal) removed; payback, $15, >$100 and CFO gates live only in the budget_fit column. Buy no longer silently becomes Watch for lack of sourced income.',
             'Judged on what it PRODUCES: new PRODUCE lens (sellable/publishable asset classes in the deal text + theme side-hustle + API scale) feeds the 6-12 mo and 2-3 y horizons.',
             'Three horizons scored and shown: 0-90 d (route, gap, refund risk), 6-12 mo (produce, passive, gap), 2-3 y (produce, AppSumo proof, bot breadth).',
             'Vendor age replaced by AppSumo market proof (shrunk rating x review volume, curated listing, customer-fave tag); a brand-new deal with 0 reviews is neutral (2.5), not penalised.',
             'No single input decides 9 lenses: CBDO potential is a 15% reviewer blend, not the source of L1-L11; no floor rule.',
             'Keyword auto-mapping de-flattened: a taxonomy theme is shrunk halfway to neutral, and a high-gap theme (e.g. automation_glue) must be confirmed by the deal text or it goes neutral (fixes Twenty Eyecare / Prompt Architects / Triplo AI style artifacts).',
             'Owned overlap counted once (theme gap); the Watch cap fires only when gap = 0, an owned tool covers the theme and the deal builds nothing new (was: any owned tool in the theme, 87% of rows).',
             'Refund window is the risk cap: RISK lens (60 d = 5, 30 d = 3, non-refundable = 1) and non-refundable paid deals cap at Watch.',
             'One job, few tools: max 3 Buy per theme, the rest Watch with the reason.',
             'Availability: deals gone from AppSumo browse (seen.json status gone, 87 rows) or ended are Skip; v6 kept scoring them.',
             'Cut points unchanged (70 / 50) so the moves come from the lenses, not from lowering the bar.']:
    p('- ' + line)
p('\n## Caveats')
for line in ['Still rule-based: theme judgments (judgments.py) and asset-class keywords are coarse. PRODUCE and the text confirmation are regex matches, not a read of the product. Treat Buy as "Buy-quality, worth a CTO/CBDO look", not a purchase order.',
             'Weights (.30/.40/.30 horizons, lens weights) are a proposal, not fitted: there are no recorded income outcomes to fit against (owned_runs.csv is empty), and only 16 owned tools overlap the master.',
             'PROOF uses AppSumo reviews, so part of the v7-vs-reviews correlation is by construction; the PROOF-free figure above is the honest one.',
             'Routes come from the v6 master (regex on tier text); ChromePilot-type browser extensions read as "api" because they offer webhooks.',
             'Deal files for older rows were fetched in Oct; seen.json status/prices are from the Nov 30 browse.',
             'Rules in force that v7 changes (free-route cap scope, payback gate moved to a column) need James/CFO approval before going live; nothing is wired into routines.']:
    p('- ' + line)
open(V.SUMMARY, 'w').write('\n'.join(o) + '\n'); print('\n'.join(o))
