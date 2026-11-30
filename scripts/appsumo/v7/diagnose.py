"""v7 diagnosis of the v6 model: structural limits, gate counts, reality checks. Read-only. Plain Python, no AI calls.
Run: python3 /workspace/appsumo/v7/diagnose.py  -> writes /workspace/appsumo/v7/DIAGNOSIS-2026-11-30.md"""
import collections as C, itertools, statistics as st, sys
from common import *
sys.path.insert(0, f'{A}/v6'); sys.argv = ['x']
import score_new_v6 as S          # functions only (main() not run)
rubric, total, W6 = S.rubric, S.total, S.W6
M = load_master(); D = load_deals(); U = load_owned_usefulness()
out = []; p = out.append
n = len(M); paid = [r for r in M if float(r['plus_price']) > 0]
p(f'# v6 model diagnosis (run {S.TODAY}, master {n} rows)\n')
p('## 1. Distribution')
p(f"- Verdicts: {dict(C.Counter(r['v6_verdict'] for r in M))}; grades: {dict(C.Counter(r['grade'] for r in M))}")
sc = [float(r['v6_score']) for r in M]
p(f'- v6 score: max {max(sc)}, median {st.median(sc)}, mean {round(st.mean(sc),1)}; >=70 (A): {sum(s>=70 for s in sc)}; 50-69: {sum(50<=s<70 for s in sc)}; <30: {sum(s<30 for s in sc)}')
p(f"- Lens source: {dict(C.Counter(r['lens_source'] for r in M))}")
auto = [r for r in M if r['lens_source'] == 'auto']
p(f"- Auto (keyword-mapped) rows: {len(auto)}; distinct v6 scores among them: {len(set(r['v6_score'] for r in auto))}; distinct lens vectors: {len(set(tuple(r['L%d'%i] for i in range(1,13)) for r in auto))}")
p(f"- All {n} rows have L2 cash <= 1 (L2=0: {sum(r['L2']=='0' for r in M)}, L2=1: {sum(r['L2']=='1' for r in M)}); L6 demand = 0 on {sum(r['L6']=='0' for r in M)}")
# 2. ceilings
p('\n## 2. Ceilings')
for role, skip in (('other', False), ('enabler/operator', True)):
    L = [5]*12; L[1] = 1; L[5] = 0
    p(f'- Theoretical v6 max, {role}, L2 capped 1 and no demand evidence: {total(L, W6, skip)}')
best = {}
for pot, ov, route, mk, skip, refund in itertools.product((1,2,3), (True, False), ('api','api_higher','csv','browser','none'), (True, False), (True, False), ('60-day refund',)):
    r = dict(potential_1to5=str(pot), owned_overlap='owned: X' if ov else 'none', plus_price='50', refund_status=refund)
    L = rubric(r, {'taxonomy': 'marketing' if mk else 'x'}, route, True)
    if route == 'browser': L[9] = max(L[9], 2); L[6] = max(L[6], 2)
    s = total(L, W6, skip); k = (pot, ov)
    if s > best.get(k, (0,))[0]: best[k] = (s, route, mk, skip)
for k, v in sorted(best.items()): p(f'- Auto new deal, potential {k[0]}, owned overlap {k[1]}: max {v[0]} (route {v[1]}, marketing tax {v[2]}, enabler/operator {v[3]})')
p('- Auto potential is 1 + (theme gap>=2 and no owned tool) + (theme passive>=4 and API): max 3. Themes that can reach potential 3: ' +
  ', '.join(t for t, v in J.THEMES.items() if v['gap'][0] >= 2 and not [o for o in v['owned'] if not o.lower().startswith('none')] and v['passive'][0] >= 4) or 'none')
p('  Themes with gap>=2 at all: ' + ', '.join(f"{t} (gap {v['gap'][0]}, passive {v['passive'][0]}, owned {len(v['owned'])})" for t, v in J.THEMES.items() if v['gap'][0] >= 2))
p(f"- Theme side-hustle (sh) values across {len(J.THEMES)} themes: {dict(C.Counter(v['sh'][0] for v in J.THEMES.values()))} (max 2 of 5 anywhere); gap values: {dict(C.Counter(v['gap'][0] for v in J.THEMES.values()))}")
# 3. gates
p('\n## 3. Gates (how many rows each one binds)')
gate_fail = [r for r in paid if r['payback_gate'].startswith('FAIL')]
p(f'- Payback gate: FAIL on {len(gate_fail)} of {len(paid)} paid deals (100%); PASS only on the {n-len(paid)} $0 deals. Reason in code: no deal is allowed a sourced saving (only xAI+Cursor Grok turns count, and no new deal is credited with removing one).')
p('  => Buy is unreachable for ANY paid deal regardless of score (score_new_v6.py line 143 / rescore_v6.py line 168).')
p(f"- Free/owned-route flag (R5 Watch cap): {sum('free/owned route not ruled out' in r['payback_gate'] for r in M)} rows ({round(100*sum('free/owned route not ruled out' in r['payback_gate'] for r in M)/n)}%). Trigger = theme has ANY owned tool, not the same job priced free.")
fl = [r for r in M if 'floor rule' in r['verdict_basis']]
p(f'- Floor rule (no lens >=2 on L1/L2/L3/L5/L9): fails {len(fl)} rows ({round(100*len(fl)/n)}%). L2 can never reach 2 (R1), so the floor really needs L1/L3/L5/L9, all driven by one input (potential).')
p(f"- Grade threshold: {sum(r['grade']=='C' for r in M)} rows below 50; 0 rows >= 70.")
p(f"- Cash lens cap (L2<=1): binds all {n}; costs every enabler/operator deal >= {round(15*0.8/81*100,1)} pts and every 'other' deal >= 12 pts, and the same missing income is charged again by the payback gate (double count).")
p(f"- Route none (G1): {sum(r['route']=='none' for r in M)}; ended per files: {sum('ended' in r['verdict_basis'] or 'end date already passed' in r['verdict_basis'] for r in M)}")
# potential drives everything
cb = load_cbdo()
pc = C.Counter(cb[s]['potential_1to5'] for s in cb)
p(f"\n## 4. One input decides the score\n- CBDO potential_1to5 over 522 reviewed: {dict(pc)}. In rubric(), potential sets L1, L2, L3, L4, L5, L7, L8, L9 and L11 (9 of 12 lenses). Potential 1 => L1<=1, L2=0, L3-L5=0, L7<=1, L8=0, L9=0, L11=0 => floor fail => Skip.")
bp = C.defaultdict(list)
for r in M:
    if r['slug'] in cb: bp[cb[r['slug']]['potential_1to5']].append(r['v6_verdict'])
p('- v6 verdict by CBDO potential: ' + '; '.join(f'p{k}: {dict(C.Counter(v))}' for k, v in sorted(bp.items())))
# 5. reality
p('\n## 5. Reality checks')
S2 = [r for r in M if r['slug'] in D]; v6 = [float(r['v6_score']) for r in S2]
for k in ('review_count', 'current_purchases', 'question_count'):
    p(f"- Spearman(v6 score, AppSumo {k}) = {spearman(v6, [float(D[r['slug']].get(k) or 0) for r in S2])} (n={len(S2)})")
rr = [r for r in S2 if D[r['slug']].get('average_rating') and (D[r['slug']].get('review_count') or 0) >= 10]
p(f"- Spearman(v6 score, rating) on deals with >=10 reviews = {spearman([float(r['v6_score']) for r in rr], [float(D[r['slug']]['average_rating']) for r in rr])} (n={len(rr)})")
big = [r for r in S2 if (D[r['slug']].get('review_count') or 0) >= 100 and float(D[r['slug']].get('average_rating') or 0) >= 4.5]
p(f"- Deals with >=100 reviews and rating >=4.5: {len(big)}; v6 verdicts: {dict(C.Counter(r['v6_verdict'] for r in big))}")
sel = [r for r in S2 if D[r['slug']].get('listing_type') in ('select', 'original', 'plus_exclusive')]
p(f"- AppSumo curated listings (select/original/plus_exclusive): {len(sel)}; v6 verdicts: {dict(C.Counter(r['v6_verdict'] for r in sel))}")
ow = [(U[r['slug']], r) for r in M if r['slug'] in U]
for lvl in ('High', 'Med', 'Low'):
    g = [r for (nm, u), r in ow if u == lvl]
    if g: p(f"- Owned tools James rates {lvl} that are in the master: {len(g)}: " + ', '.join(f"{r['name']} {r['v6_score']} {r['v6_verdict']}" for r in g))
p('- Owned backtest (deal-db/backtest-owned-2026-10-29.md): Followr, SendFox, Kit, Canva, FlexClip (weekly-used) all scored Skip under v5; v6 lifted only Followr/SendFox/Kit/Canva to Watch-quality with hand-set lenses.')
open('/workspace/appsumo/v7/DIAGNOSIS-2026-11-30.md', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
