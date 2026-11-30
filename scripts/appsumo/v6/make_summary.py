"""Builds rescore-v6-SUMMARY.md from the v6 CSV. Plain Python, no model calls."""
import csv, collections
CSV='/workspace/appsumo/reports/rescore-v6-522-2026-10-30.csv'; OUT='/workspace/appsumo/reports/rescore-v6-SUMMARY.md'
R=list(csv.DictReader(open(CSV)))
c5=collections.Counter(r['v5_verdict_official'] for r in R); c6=collections.Counter(r['v6_verdict'] for r in R)
cb=collections.Counter(r['cbdo_reassess_verdict'] for r in R)
L=[]; a=L.append
a('# AppSumo v6 rescore of all 522 held deals (Fri Oct 30 2026, ET)\n')
a('Read-only run: nothing bought, claimed, signed up for or sent. Plain Python (`/workspace/appsumo/v6/rescore_v6.py`), no per-deal model calls. v6 rules approved by James 11:51 PM ET Oct 29. EST = estimate.\n')
a('## Counts\n')
a('| Verdict | v5 (scores_v5-2026-10-29.csv) | CBDO full reassess | v6 |\n|---|---|---|---|')
for v in ('Buy','Watch','Skip'): a(f'| {v} | {c5.get(v,0)} | {cb.get(v,0)} | {c6.get(v,0)} |')
g=collections.Counter(r['grade'] for r in R)
a(f"\nGrades v6: A {g.get('A',0)}, B {g.get('B',0)}, C {g.get('C',0)}. **No deal reaches Buy**: none is grade A, and every priced deal fails the payback gate because no deal has a sourced saving (only xAI+Cursor Grok usage, $65.10/mo, is creditable and no deal removes a sourced Grok turn). Can spend now: none (priced deals are Watch at best; Nov 1 CFO review is the earliest buy date).\n")
a('## Top 25 by v6 score\n')
a('| # | Deal | Price | v5 | v6 score | Grade | v6 verdict | Why | Argue against |\n|---|---|---|---|---|---|---|---|---|')
top=sorted(R,key=lambda r:-float(r['v6_score']))[:25]
for i,r in enumerate(top,1):
    a(f"| {i} | [{r['name']}]({r['url']}) | ${r['plus_price']} | {r['v5_verdict_official']} | {r['v6_score']} | {r['grade']} | {r['v6_verdict']} | {r['why']} | {r['argue_against']} |")
a('\n## Every Buy/Watch change vs v5\n')
a('| Deal | Price | Old -> New | v6 score | Reason |\n|---|---|---|---|---|')
for r in R:
    if r['change_vs_v5']!='same':
        a(f"| {r['name']} | ${r['plus_price']} | {r['change_vs_v5']} | {r['v6_score']} | {r['change_reason']} |")
a('\nUnchanged Watch (v5 Watch, v6 Watch): ' + ', '.join(f"{r['name']} {r['v6_score']}" for r in R if r['v5_verdict_official']=='Watch' and r['v6_verdict']=='Watch') + '.\n')
a('## Deadlines in the next 7 days (end date per files, ET)\n')
a('| Deal | Price | Ends (ET) | v6 verdict | Before Nov 1 buy date? |\n|---|---|---|---|---|')
for r in sorted([r for r in R if r['deadline_next_7_days']],key=lambda r:r['deadline_iso']):
    a(f"| {r['name']} | ${r['plus_price']} | {r['deadline_et']} | {r['v6_verdict']} | {r['lapses_before_nov1_buy_date'] or 'no'} |")
a('\nMini Course Generator: written resale terms needed by Nov 4, else it lapses Nov 5 12:59 AM ET. Seline ends Nov 2 12:59 AM ET (Litlyx is the no-deadline fallback). AdaptlyPost ends Fri Oct 30 1:00 PM ET, before the Nov 1 buy date.\n')
a('## Money gates (separate columns, not in the score)\n')
a('- Payback gate: 12-month sourced base case (90 days if non-refundable) + refund window or cancel check + free/owned route ruled out. Result: PASS only for $0 deals; FAIL for all priced deals (no sourced base case).')
a('- $15 rule: informational only. Nov 1 freeze and monthly cap: set the buy date only. Over $100 and irreversible: CEO sign-off (column `over_100_to_CEO`).\n')
a('## Caveats and assumptions\n')
a('1. **Rescale base (matters)**: CTO text says enabler/operator totals rescale "over 77" (the W5 figure: L3-L6 = 23 pts). Under W6, L3-L6 weigh 19, so the remaining weight is 81 and the script rescales over **81** (keeps 100 = all lenses at 5). If James meant a literal /77 with W6 points (column `v6_score_if_over77_literal`), PosteAhora becomes 70.4 = grade A (Buy-quality) but stays **Watch** because the payback gate fails; Nuwtonic (51.7), Krosspost and AvoMap (50.6) would move Skip -> Watch; Adease, Hookest and Honeylog reach 51.7 but still fail the floor rule. Needs a one-line CTO/James ruling.')
a('2. **Which roles skip L3-L6**: CTO md says enabler AND operator; CTO code skipped for every non-product pool. Script follows the md (enabler + operator); role `other` keeps all 12 lenses. Roles come from reassess_ALL.csv (Pin Generator is `operator` there, `enabler` in deals.py; no score effect since both skip).')
a('3. **Lens inputs**: 22 deals use hand-set lenses from the backtest (deals.py), adjusted by v6 rules (L2 cut to 1 where the case was an estimate: PosteAhora, Pin Generator, CandyIcons, Mini Course Generator). The other 500 use a plain rubric mapped from CBDO fields (potential, overlap, route, refund, taxonomy). Rubric vs hand-set mean gap on the 22: about 8 pts, so rubric scores are coarse; none of the 500 rubric deals reaches 50 (highest 49.1).')
a('4. **Route detection** is regex on deal-page facts (API/MCP/webhook in the entry tier = api; in a higher tier, FAQ or via Zapier/Make/n8n = api_higher; CSV/bulk = csv; courses/desktop/mobile = none; else browser on the saved box session). Not verified per deal.')
a('5. **Free route priced (R4)** only for the 6 social posting tools where the CTO priced it (~40 James min/mo, ~$20/mo EST). Other free routes have no turn counts in the files, so they stay unpriced; free-route rule then caps them at Watch (R5), never Skip.')
a('6. **Product-line tools lose L3**: R2 drops L3-L6 for every enabler/operator, including asset/product tools such as CandyIcons (hand-set L3 new line = 3), which is why it falls to Skip. The CTO code only dropped L3-L6 for non-product pools; with all 12 lenses CandyIcons would score about 36.6, still Skip (L2 is now 1 and L10 is 2).')
a('7. **v5 numbers**: the v5 file has verdicts only. `v5_score_ref` is the backtest v5 score for the 22 and a W5 rubric score for the rest (reference only). The change column uses the official v5 verdict.')
a('8. **Deadlines** come from deal-page facts captured Oct 28-29 and are not live-checked; most deals (about 450) show no end date in the files. Times converted from the page offsets to ET.')
a('9. **Not verified**: no prices, limits or reviews re-checked live; no sourced savings exist for any deal; James-minute and income cases are estimates; unsourced income caps L2 at 1.\n')
a('Files: full CSV `/workspace/appsumo/reports/rescore-v6-522-2026-10-30.csv`; PDF `/workspace/appsumo/reports/rescore-v6-2026-10-30.pdf`; script `/workspace/appsumo/v6/rescore_v6.py`.')
open(OUT,'w').write('\n'.join(L)+'\n'); print('wrote',OUT)
