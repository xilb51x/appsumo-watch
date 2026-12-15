# Flowtiq  
https://appsumo.com/products/flowtiq/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-15T03:50:37-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Solo at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-10-01; dates {'start_date': '2026-12-14T17:23:04.694542-06:00', 'end_date': None, 'schema_end_date': '2027-12-15T02:50:26.555057-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Solo** $49.0 (Lifetime Deal): Team Members: 1; AI actions per month: 250
- **Team** $119.0 (Lifetime Deal): Team Members: 3; AI actions per month: 750
- **Business** $199.0 (Lifetime Deal): Team Members: 5; AI actions per month: 1500

### Pre-fill: overlap and gap
- AppSumo subcategory `client-management` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/webhook but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/2 entry-tier items are No/0. Key: Team Members: 1; AI actions per month: 250
- Vendor health: **0** - 0 reviews; founded 2026-10
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What do I get with the Solo tier?** Lifetime access to Flowtiq for 1 person with all 8 modules: CRM, Email Hub, Calendar, Tasks, Time Tracking, Invoices, Social and the AI Assistant. It includes 250 AI actions every month.
- **Can I move to a bigger tier later?** Yes. Change tier from your AppSumo products page and your workspace updates right away, with your data untouched.
- **Do I need a Google account?** No, you can sign up with any email address. To send email from your own address and sync your calendar, you connect Gmail and Google Calendar.
- **Can I post to Facebook and Instagram?** Not yet. LinkedIn publishing works today. Facebook and Instagram publishing is waiting on Meta's app review and will be added to every tier at no extra cost once Meta approves it.
- **Does my data train AI models?** No. Prompts and records are used only to answer your request and are never used to train AI models.
- **What does the AI actually do?** It works across your CRM, tasks and email: it drafts follow-ups, coaches your deals and gives you a daily brief of what needs you today. Your AI actions reset every month.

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

_Next: read full Q&A with `python3 qa_fetch.py flowtiq` then `python3 qa_scan.py flowtiq`._
