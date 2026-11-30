"""10 deals closest to a buy, one missing piece each. Plain script, no AI.
v6 (Oct 30 2026): reads the v6 rescore of all 522 deals, /workspace/appsumo/reports/rescore-v6-522-2026-10-30.csv
(re-run /workspace/appsumo/v6/rescore_v6.py first to refresh it). v5 version backed up as closest_to_buy.py.bak-v5-2026-10-29.
Closeness = v6 quality score + 10 if a sourced 12-mo base case exists (payback gate PASS on a priced deal, or a CBDO combo with
base payback <= month 4 in portfolio-combos-2026-10-29.csv) + 10 if cost is $0 - 100 if the deal lapses before the Nov 1 buy date
or has already ended. Skip-verdict deals are left out. Note: CBDO combo cases are estimates (EST), kept as in the v5 version of this script."""
import csv,re,os
H=os.path.dirname(os.path.abspath(__file__)); DB=os.path.dirname(H)
# Oct 30 2026: default is the running master (522 seed + every deal auto-scored by v6/score_new_v6.py); falls back to the 522 file.
MASTER='/workspace/appsumo/reports/v6-master-scores.csv'
V6=os.environ.get('V6_CSV',MASTER if os.path.exists(MASTER) else '/workspace/appsumo/reports/rescore-v6-522-2026-10-30.csv')
S=list(csv.DictReader(open(V6)))
combo_slugs={}
for r in csv.DictReader(open(f'{DB}/portfolio-combos-2026-10-29.csv')):
    pm=re.match(r'\d+',r['payback_month_base'] or '')
    if pm and int(pm.group())<=4:
        for nm in re.findall(r'([A-Za-z][\w.\- ]+?) \$',r['parts_plus_price']): combo_slugs.setdefault(re.sub(r'[^a-z0-9]','',nm.lower()),r['combo_id'])
out=[]
for s in S:
    if s['v6_verdict']=='Skip': continue
    nm=re.sub(r'[^a-z0-9]','',s['name'].lower())
    combo=next((v for k,v in combo_slugs.items() if k[:6] in nm or nm[:6] in k),'')
    price=float(s['plus_price'])
    c=float(s['v6_score'])
    c+=10 if (price>0 and s['payback_gate'].startswith('PASS')) or combo else 0
    c+=10 if price==0 else 0
    c-=100 if (s['lapses_before_nov1_buy_date'] or s['deadline_et'].startswith('ENDED')) else 0
    out.append(dict(closeness=round(c,1),deal=s['name'],url=s['url'],plus_price=s['plus_price'],v6_score=s['v6_score'],grade=s['grade'],
        v6_verdict=s['v6_verdict'],payback_gate=s['payback_gate'],cbdo_combo=combo,missing_piece=s['missing_piece'],deadline=s['deadline_et'],
        can_spend_now=s['can_spend_now']))
out.sort(key=lambda r:(-r['closeness'],float(r['plus_price'])))
with open(f'{H}/closest_to_buy.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(out[0])); w.writeheader(); w.writerows(out[:10])
for i,r in enumerate(out[:10],1): print(i,r['closeness'],r['deal'],r['plus_price'],r['cbdo_combo'],'->',r['missing_piece'][:90])
