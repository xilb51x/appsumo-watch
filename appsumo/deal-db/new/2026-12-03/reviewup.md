# ReviewUp  
https://appsumo.com/products/reviewup/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-03T06:32:15-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 1
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-11-01; dates {'start_date': '2026-12-02T15:50:57.849677-06:00', 'end_date': None, 'schema_end_date': '2027-12-03T05:00:42.880347-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $49.0 (Lifetime Deal): Google Review QR stands: Yes; AI reply drafter: Yes; 30 AI drafts/month: Yes; BYO Gemini key option: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `feedback-reviews` -> capability pool `forms_surveys` (capability-pools.md section 13)
- Owned tools in that pool (capabilities.csv): MetaSurvey [Med] Code-based x3 -> Plan 2

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/4 entry-tier items are No/0. Key: Google Review QR stands: Yes; AI reply drafter: Yes; 30 AI drafts/month: Yes; BYO Gemini key option: Yes
- Vendor health: **0** - 0 reviews; founded 2026-11
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Is this allowed under Google's review policies?** Yes, used as designed. Google prohibits fake engagement, gating (asking only happy customers), and incentives for reviews. ReviewUp sends every customer to the same Google review page with the same invitation, no gating, no incentives.
- **Do I need to authorize access to my Google account?** No. ReviewUp never asks for your Google login or access to your Google Business Profile. You paste in the public review link you already share, the QR opens that page directly, and you read and post replies on Google yourself.
- **What happens when my 3 free AI reply drafts run out?** Everything else keeps working: your counter card, review link, ask scripts, and review log stay available. Only new AI drafts pause until you unlock lifetime access ($49 once), which includes 30 Gemini AI reply drafts per month.
- **Does ReviewUp count how many customers scan the card?** No. Scans open Google directly, so they never pass through ReviewUp. You can log your public Google review count whenever you check it, and watch the trend over time.
- **Is the $49 really a single payment?** Yes, one checkout, lifetime access, nothing renews. It also comes with a 7-day money-back guarantee.
- **How do I sign in?** With your email. ReviewUp sends a one-time 6-digit code that expires in 15 minutes, no password to create or remember.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 2 | |
| Real limits | 10 | 5 | |
| Vendor health | 10 | 0 | |
| Passive fit | 15 |  | |
| Bots that would use it | 5 |  | |
| Side-hustle angle | 5 |  | |
| Price/budget fit | 10 | 3 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py reviewup` then `python3 qa_scan.py reviewup`._
