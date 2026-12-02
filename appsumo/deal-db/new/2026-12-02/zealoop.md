# Zealoop  
https://appsumo.com/products/zealoop/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-02T13:11:51-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Solo at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-08-04; dates {'start_date': '2026-12-02T06:38:55.112415-06:00', 'end_date': None, 'schema_end_date': '2027-12-02T12:08:04.156658-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Solo** $49.0 (Lifetime Deal): Conversations a month: 100; Knowledge sources: 15; Tables: 2; Actions: 3; Team seats: 2; Multi-step procedures: No; Email channel: No; Zealoop branding removed: No; Copilot for your team: No; Public API: No
- **Team** $129.0 (Lifetime Deal): Conversations a month: 300; Knowledge sources: 50; Tables: 5; Actions: 15; Team seats: 5; Multi-step procedures: Yes; Email channel: Yes; Zealoop branding removed: Yes; Copilot for your team: No; Public API: No
- **Business** $299.0 (Lifetime Deal): Conversations a month: 800; Knowledge sources: 100; Tables: 15; Actions: 40; Team seats: 15; Multi-step procedures: Yes; Email channel: Yes; Zealoop branding removed: Yes; Copilot for your team: Yes; Public API: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `helpdesk` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **1** - Entry tier says: Public API: No
- Real limits: **3** - 5/10 entry-tier items are No/0. Key: Conversations a month: 100; Knowledge sources: 15; Tables: 2; Actions: 3
- Vendor health: **0** - 0 reviews; founded 2026-08
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Is this lifetime access?** Yes, you pay once and keep the features in your tier for the life of the product.
- **What counts as a conversation?** One thread with one visitor counts once, however many messages it contains.
- **What happens when I reach my monthly conversation limit?** New visitors get a holding reply, their conversation lands in your inbox, and the account owner gets an email.
- **What can Zealoop learn from?** You can add a sitemap, a URL, a PDF or a pasted snippet as a knowledge source.
- **Can the agent change customer data on its own?** No, a write action is proposed to the customer and runs only after they confirm it.
- **Is my customers' data used to train models?** No, we do not use your customers' conversations to train models.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 1 | |
| Real limits | 10 | 3 | |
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

_Next: read full Q&A with `python3 qa_fetch.py zealoop` then `python3 qa_scan.py zealoop`._
