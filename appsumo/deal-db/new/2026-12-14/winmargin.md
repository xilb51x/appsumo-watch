# WinMargin  
https://appsumo.com/products/winmargin/

**Why in this batch:** RADAR (labs); price $229.0 -> $99.0; Plus price $206.1 -> $89.1; tiers [['1 Code', 229.0]] -> [['1 Code', 99.0]]  
**Fetched:** 2026-12-14T06:31:44-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $99.0 (Plus price on listing: $89.1)
- Refund window: 60 days; redeem within: None days; max stack: 1
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-11-11; dates {'start_date': '2026-12-12T17:32:49.169741-06:00', 'end_date': None, 'schema_end_date': '2027-12-14T05:31:43.651643-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $99.0 (Lifetime Deal): Quoting: Yes; Invoicing: Yes; Scheduling: Yes; Direct payments: Yes; Reminders: Yes; Follow-ups: Yes; Job costing: Yes; Client records: Yes; Reports: Yes; Time & expenses: Yes; Online booking: Yes; Review requests: Yes; QuickBooks sync: Yes; Customer financing: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `client-management` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)
- **NO-GO hint:** text matches a ruled-out category (reviews/reputation, done-for-you, lead lists, SEO reports). Default Skip.

### Auto-scores (0-5)
- API/webhook/MCP in tier: **0** - No API, webhook or MCP mentioned for this deal
- Real limits: **5** - 0/15 entry-tier items are No/0. Key: Quoting: Yes; Invoicing: Yes; Scheduling: Yes; Direct payments: Yes
- Vendor health: **0** - 0 reviews; founded 2026-11
- Price/budget fit: **2** - Entry $99 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What is WinMargin and how does the free trial work?** WinMargin is profit-first business management software for service businesses. The trial runs 14 days, free, no card required.
- **What does it cost after the trial?** $29/mo (list $49), tax included. Or skip the subscription with the AppSumo lifetime deal: one payment of $99 for lifetime access (regular price $249).
- **Is lifetime really lifetime?** Yes. One payment of $99 on AppSumo covers access for the life of the product — no monthly bill ever. The regular price is $249.
- **What happens when the founding offer closes?** This lifetime deal is a limited-time offer. When it ends, WinMargin goes back to subscription only — $29/mo or $319/yr — and everyone who bought the lifetime deal keeps their lifetime access.
- **Can I cancel? What about refunds?** Cancel anytime from Settings; access runs to the end of the paid month. AppSumo purchases carry AppSumo's 60-day refund policy — buyers can refund through AppSumo within 60 days of purchase.
- **Does it work on my phone?** Yes, WinMargin runs in your phone's browser, and the Android app is live on Google Play. An iOS app is in Apple's review.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 0 | |
| Real limits | 10 | 5 | |
| Vendor health | 10 | 0 | |
| Passive fit | 15 |  | |
| Bots that would use it | 5 |  | |
| Side-hustle angle | 5 |  | |
| Price/budget fit | 10 | 2 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py winmargin` then `python3 qa_scan.py winmargin`._
