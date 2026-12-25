# Promised  
https://appsumo.com/products/promised/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-25T06:31:55-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Tier 1 at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 2
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2020-05-26; dates {'start_date': '2026-12-24T10:56:01.281040-06:00', 'end_date': None, 'schema_end_date': '2027-12-25T05:30:48.496529-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Tier 1** $49.0 (Lifetime Deal): Open invoices: Up to 30; Payment plans: Not offered; Workspaces: One
- **Tier 2** $99.0 (Lifetime Deal): Open invoices: Up to 100; Payment plans: Offered; Workspaces: One

### Pre-fill: overlap and gap
- AppSumo subcategory `accounting` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions mcp but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/3 entry-tier items are No/0. Key: Open invoices: Up to 30; Payment plans: Not offered; Workspaces: One
- Vendor health: **2** - 0 reviews; founded 2020-05
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Will Promised send anything without my approval?** No. Nothing sends on its own. Promised prepares each chase and the owner approves every message before it goes out.
- **When does my first chase go out?** A friendly first reminder can be prepared in the seven days before an invoice's due date, and on the due day itself. If no reminder has gone out by then, the first overdue reminder is prepared the first morning after the due date. Already-overdue invoices join the first queue straight away.
- **Can a customer pay in parts?** Yes, on Tier 2. You can offer a payment plan, by default two parts over 30 days, and customers can set up their own plan on the pay page, up to 6 parts within 180 days by default. Tier 1 does not offer payment plans.
- **Do my customers pay through Promised?** No. Customers pay the firm directly, on the firm's own payment page or by its usual methods. Money never passes through Promised.
- **Can I cancel at any time?** Yes. Once a subscription is live, you can cancel it from Billing at any time with no exit interview. Your invoices and promise records stay exportable.
- **How does the free start work?** Your first 20 chases are free, with no card and no time limit. A chase is one reminder send through the approval funnel. Sending pauses at the 20th free chase until you subscribe.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 2 | |
| Real limits | 10 | 5 | |
| Vendor health | 10 | 2 | |
| Passive fit | 15 |  | |
| Bots that would use it | 5 |  | |
| Side-hustle angle | 5 |  | |
| Price/budget fit | 10 | 3 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py promised` then `python3 qa_scan.py promised`._
