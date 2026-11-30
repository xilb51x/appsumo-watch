"""2-page PDF of the v6 rescore (reportlab, no AI)."""
import csv, collections
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Table, TableStyle, PageBreak, Spacer
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import inch
OUT='/workspace/appsumo/reports/rescore-v6-2026-10-30.pdf'
R=list(csv.DictReader(open('/workspace/appsumo/reports/rescore-v6-522-2026-10-30.csv')))
FS=7
B=ParagraphStyle('b',fontName='Helvetica',fontSize=FS,leading=FS*1.2,spaceAfter=1.5)
H=ParagraphStyle('h',parent=B,fontName='Helvetica-Bold',fontSize=8.8,leading=10.4,spaceBefore=3,spaceAfter=1.5,textColor=colors.HexColor('#12355b'))
T=ParagraphStyle('t',parent=B,fontName='Helvetica-Bold',fontSize=12.5,leading=14.5)
S=ParagraphStyle('s',parent=B,fontSize=6.2,leading=7.3,spaceAfter=0); SB=ParagraphStyle('sb',parent=S,fontName='Helvetica-Bold')
def P(t,st=B): return Paragraph(str(t).replace('&','&amp;').replace('<','&lt;'),st)
def tbl(rows,cw):
    t=Table([[P(c,SB if i==0 else S) for c in r] for i,r in enumerate(rows)],colWidths=[x*inch for x in cw],repeatRows=1)
    t.setStyle(TableStyle([('GRID',(0,0),(-1,-1),0.3,colors.HexColor('#9aa7b4')),('VALIGN',(0,0),(-1,-1),'TOP'),
      ('LEFTPADDING',(0,0),(-1,-1),2),('RIGHTPADDING',(0,0),(-1,-1),2),('TOPPADDING',(0,0),(-1,-1),1),('BOTTOMPADDING',(0,0),(-1,-1),1),
      ('BACKGROUND',(0,0),(-1,0),colors.HexColor('#dfe8f1'))])); return t
c5=collections.Counter(r['v5_verdict_official'] for r in R); c6=collections.Counter(r['v6_verdict'] for r in R)
s=[P('AppSumo v6 rescore: all 522 held deals',T),
   P('For James, Fri Oct 30 2026 (ET). Read-only: nothing bought, claimed or sent. Plain Python scoring, no per-deal model calls. Full table: rescore-v6-522-2026-10-30.csv; detail: rescore-v6-SUMMARY.md. EST = estimate.',S),
   P('1. Counts',H),
   tbl([['Verdict','v5','v6'],['Buy',c5.get('Buy',0),c6.get('Buy',0)],['Watch',c5.get('Watch',0),c6.get('Watch',0)],['Skip',c5.get('Skip',0),c6.get('Skip',0)]],[0.8,0.6,0.6]),
   P('No Buy: no deal is grade A (top is PosteAhora 66.9), and every priced deal fails the payback gate (no sourced saving; only xAI+Cursor Grok usage, $65.10/mo, is creditable). Can spend now: none. Earliest buy date: Nov 1 CFO review.',B),
   P('2. Top 25 by v6 score',H)]
top=sorted(R,key=lambda r:-float(r['v6_score']))[:25]
rows=[['#','Deal','Price','v5','v6','Verdict','Why','Argue against']]
for i,r in enumerate(top,1): rows.append([i,r['name'][:34],'$'+r['plus_price'],r['v5_verdict_official'],r['v6_score'],r['v6_verdict'],r['why'],r['argue_against']])
s.append(tbl(rows,[0.2,0.95,0.42,0.38,0.3,0.42,2.45,2.38]))
s.append(PageBreak())
s.append(P('3. Buy/Watch changes vs v5',H))
rows=[['Deal','Price','Old -> New','v6','Reason']]
for r in R:
    if r['change_vs_v5']!='same': rows.append([r['name'][:34],'$'+r['plus_price'],r['change_vs_v5'],r['v6_score'],r['change_reason']])
s.append(tbl(rows,[1.2,0.45,0.75,0.35,4.75]))
s.append(P('4. Deadlines in the next 7 days (files, ET)',H))
rows=[['Deal','Price','Ends (ET)','v6','Before Nov 1 buy date']]
for r in sorted([r for r in R if r['deadline_next_7_days']],key=lambda r:r['deadline_iso']):
    rows.append([r['name'][:40],'$'+r['plus_price'],r['deadline_et'],r['v6_verdict'],r['lapses_before_nov1_buy_date'] or 'no'])
s.append(tbl(rows,[2.2,0.5,1.7,0.5,1.2]))
s.append(P('Mini Course Generator needs written resale terms by Nov 4 (lapses Nov 5 12:59 AM ET). Seline ends Nov 2 12:59 AM ET; Litlyx is the no-deadline fallback.',S))
s.append(P('5. Money gates (separate from score)',H))
s.append(P('Payback gate = 12-month sourced base case (90 days if non-refundable) + refund window or cancel check + free/owned route ruled out: PASS only for $0 deals, FAIL for all priced deals. $15 rule informational. Nov 1 freeze / monthly cap set the buy date only. Over $100 irreversible: CEO sign-off.',B))
s.append(P('6. Caveats',H))
for t in ['Rescale base: CTO text says "over 77" (W5 figure). Under W6, L3-L6 weigh 19, so the script rescales over 81. With a literal /77, PosteAhora = 70.4 (grade A, still Watch: payback gate fails); Nuwtonic, Krosspost, AvoMap would move Skip -> Watch. Needs a one-line ruling.',
          'L3-L6 dropped for enabler AND operator (CTO md wording); CTO code dropped them only for non-product pools. CandyIcons loses its L3=3 but stays Skip either way (about 36.6 with all lenses).',
          '22 deals use hand-set backtest lenses (L2 cut to 1 where the case was an estimate); 500 use a plain rubric from CBDO fields (mean gap vs hand-set about 8 pts; highest rubric deal 49.1).',
          'Routes are regex-detected from deal-page facts; free route priced only for the 6 social posting tools (~$20/mo EST James minutes). v5 file has verdicts only; v5 scores shown are reference.',
          'Not verified live: prices, limits, reviews, end dates (from Oct 28-29 page captures; ~450 deals show no end date). No sourced savings exist for any deal.']:
    s.append(P('- '+t,S))
doc=SimpleDocTemplate(OUT,pagesize=letter,leftMargin=0.4*inch,rightMargin=0.4*inch,topMargin=0.4*inch,bottomMargin=0.4*inch,title='AppSumo v6 rescore 2026-10-30')
doc.build(s); print('wrote',OUT)
