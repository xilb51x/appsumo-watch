# v6 model diagnosis (run 2026-11-30, master 1029 rows)

## 1. Distribution
- Verdicts: {'Watch': 32, 'Skip': 997}; grades: {'B': 36, 'C': 993}
- v6 score: max 66.9, median 23.2, mean 25.2; >=70 (A): 0; 50-69: 36; <30: 910
- Lens source: {'hand-set (backtest deals.py)': 22, 'auto': 507, 'rubric (CBDO fields)': 500}
- Auto (keyword-mapped) rows: 507; distinct v6 scores among them: 20; distinct lens vectors: 15
- All 1029 rows have L2 cash <= 1 (L2=0: 862, L2=1: 167); L6 demand = 0 on 1016

## 2. Ceilings
- Theoretical v6 max, other, L2 capped 1 and no demand evidence: 84.0
- Theoretical v6 max, enabler/operator, L2 capped 1 and no demand evidence: 85.2
- Auto new deal, potential 1, owned overlap False: max 32.1 (route api, marketing tax True, enabler/operator True)
- Auto new deal, potential 1, owned overlap True: max 29.6 (route api, marketing tax True, enabler/operator True)
- Auto new deal, potential 2, owned overlap False: max 54.1 (route api, marketing tax True, enabler/operator True)
- Auto new deal, potential 2, owned overlap True: max 49.1 (route api, marketing tax True, enabler/operator True)
- Auto new deal, potential 3, owned overlap False: max 63.0 (route api, marketing tax True, enabler/operator True)
- Auto new deal, potential 3, owned overlap True: max 56.0 (route api, marketing tax True, enabler/operator True)
- Auto potential is 1 + (theme gap>=2 and no owned tool) + (theme passive>=4 and API): max 3. Themes that can reach potential 3: automation_glue
  Themes with gap>=2 at all: tts (gap 2, passive 3, owned 3), image_edit (gap 2, passive 2, owned 3), image_api (gap 3, passive 4, owned 1), automation_glue (gap 4, passive 5, owned 1), rss_monitor (gap 2, passive 5, owned 4)
- Theme side-hustle (sh) values across 62 themes: {1: 16, 0: 41, 2: 5} (max 2 of 5 anywhere); gap values: {0: 38, 1: 19, 2: 3, 3: 1, 4: 1}

## 3. Gates (how many rows each one binds)
- Payback gate: FAIL on 991 of 991 paid deals (100%); PASS only on the 38 $0 deals. Reason in code: no deal is allowed a sourced saving (only xAI+Cursor Grok turns count, and no new deal is credited with removing one).
  => Buy is unreachable for ANY paid deal regardless of score (score_new_v6.py line 143 / rescore_v6.py line 168).
- Free/owned-route flag (R5 Watch cap): 896 rows (87%). Trigger = theme has ANY owned tool, not the same job priced free.
- Floor rule (no lens >=2 on L1/L2/L3/L5/L9): fails 984 rows (96%). L2 can never reach 2 (R1), so the floor really needs L1/L3/L5/L9, all driven by one input (potential).
- Grade threshold: 993 rows below 50; 0 rows >= 70.
- Cash lens cap (L2<=1): binds all 1029; costs every enabler/operator deal >= 14.8 pts and every 'other' deal >= 12 pts, and the same missing income is charged again by the payback gate (double count).
- Route none (G1): 17; ended per files: 4

## 4. One input decides the score
- CBDO potential_1to5 over 522 reviewed: {'3': 17, '1': 411, '2': 92, '4': 2}. In rubric(), potential sets L1, L2, L3, L4, L5, L7, L8, L9 and L11 (9 of 12 lenses). Potential 1 => L1<=1, L2=0, L3-L5=0, L7<=1, L8=0, L9=0, L11=0 => floor fail => Skip.
- v6 verdict by CBDO potential: p1: {'Skip': 411}; p2: {'Watch': 3, 'Skip': 89}; p3: {'Watch': 8, 'Skip': 9}; p4: {'Watch': 2}

## 5. Reality checks
- Spearman(v6 score, AppSumo review_count) = 0.096 (n=1028)
- Spearman(v6 score, AppSumo current_purchases) = 0.038 (n=1028)
- Spearman(v6 score, AppSumo question_count) = 0.112 (n=1028)
- Spearman(v6 score, rating) on deals with >=10 reviews = -0.022 (n=337)
- Deals with >=100 reviews and rating >=4.5: 78; v6 verdicts: {'Watch': 4, 'Skip': 74}
- AppSumo curated listings (select/original/plus_exclusive): 165; v6 verdicts: {'Watch': 8, 'Skip': 157}
- Owned tools James rates High that are in the master: 8: SendFox 43.2 Skip, FlexiFunnels 29.6 Skip, Notte 29.6 Skip, Vocable AI 29.6 Skip, JoyQR 21.7 Skip, FlexClip 21.7 Skip, Kavout 21.2 Skip, Nifty 21.2 Skip
- Owned tools James rates Med that are in the master: 4: DepositPhotos 26.2 Skip, MetaSurvey - Survey, Quiz, Form 26.2 Skip, ProxiedMail 24.0 Skip, WriterZen 21.7 Skip
- Owned tools James rates Low that are in the master: 4: HoneyBill 26.2 Skip, VidTechy 26.2 Skip, Fraud Blocker - Plus Exclusive 26.2 Skip, LeadRocks 21.2 Skip
- Owned backtest (deal-db/backtest-owned-2026-10-29.md): Followr, SendFox, Kit, Canva, FlexClip (weekly-used) all scored Skip under v5; v6 lifted only Followr/SendFox/Kit/Canva to Watch-quality with hand-set lenses.
