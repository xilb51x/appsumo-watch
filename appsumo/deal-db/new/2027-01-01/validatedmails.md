# ValidatedMails  
https://appsumo.com/products/validatedmails/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2027-01-01T06:32:00-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-01-19; dates {'start_date': '2026-12-31T05:44:33.955932-06:00', 'end_date': None, 'schema_end_date': '2028-01-01T05:23:31.256007-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $49.0 (Lifetime Deal): Checks every day: 500; Bonus credits: 100,000
- **2 Codes** $98.0 (Lifetime Deal): Checks every day: 1,250; Bonus credits: 225,000
- **3 Codes** $147.0 (Lifetime Deal): Checks every day: 2,100; Bonus credits: 360,000

### Pre-fill: overlap and gap
- AppSumo subcategory `email-marketing` -> capability pool `email_sending` (capability-pools.md section 6)
- Owned tools in that pool (capabilities.csv): SendFox [High] License Tier 1 x1; SendFox Tier 1 - Plus Exclusive x1
- **NO-GO hint:** text matches a ruled-out category (reviews/reputation, done-for-you, lead lists, SEO reports). Default Skip.

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/mcp but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/2 entry-tier items are No/0. Key: Checks every day: 500; Bonus credits: 100,000
- Vendor health: **0** - 0 reviews; founded 2026-01
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Do the checks renew?** Yes. Your daily checks renew every day at midnight UTC and unused ones do not carry over. Bonus credits are added once and never expire.
- **Can I stack codes?** Yes. You can use up to 3 codes on one account, for 2,100 checks every day and 360,000 bonus credits in total.
- **What uses a check?** Each valid, risky, or invalid result uses one daily check, or one bonus credit once today's checks are used up. Unknown results and repeated addresses in a list use none.
- **Can I verify a large list in one go?** Yes. Each Excel or CSV file can have up to 200,000 rows and 10 MB, and bonus credits cover what goes over your daily checks.
- **How long does a large list take?** It depends on list size, the mail providers involved, and current demand. Large lists can take many hours and run in the background.
- **Does a valid result guarantee delivery?** No. It means our checks found a working address, but inbox placement also depends on your sender reputation and content.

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

_Next: read full Q&A with `python3 qa_fetch.py validatedmails` then `python3 qa_scan.py validatedmails`._
