# Quotarax  
https://appsumo.com/products/quotarax/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-20T06:31:46-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Quotarax Tier 1 at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-12-01; dates {'start_date': '2026-12-19T05:50:00.953690-06:00', 'end_date': None, 'schema_end_date': '2027-12-20T05:31:45.805082-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Quotarax Tier 1** $49.0 (Lifetime Deal): Budget controls: No; Supplier portal and RFQs: No; Invoice disputes/credits: No; Team seats: 3; Receiving locations: 1; Purchase orders per month: 25; Invoice scans per month: 0; Document storage: 250 MB; Approval workflows: Standard; Inventory tracking: No
- **Quotarax Tier 2** $98.0 (Lifetime Deal): Budget controls: Yes; Supplier portal and RFQs: Yes; Invoice disputes/credits: Yes; Team seats: 5; Receiving locations: 2; Purchase orders per month: 75; Invoice scans per month: 25; Document storage: 500 MB; Approval workflows: Custom; Inventory tracking: Yes
- **Quotarax Tier 3** $147.0 (Lifetime Deal): Budget controls: Yes; Supplier portal and RFQs: Yes; Invoice disputes/credits: Yes; Team seats: 10; Receiving locations: 3; Purchase orders per month: 150; Invoice scans per month: 75; Document storage: 1 GB; Approval workflows: Custom; Inventory tracking: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `accounting` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api but the entry-tier list does not confirm it (unverified)
- Real limits: **3** - 5/10 entry-tier items are No/0. Key: Budget controls: No; Supplier portal and RFQs: No; Invoice disputes/credits: No; Team seats: 3
- Vendor health: **0** - 0 reviews; founded 2026-12
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **How is Quotarax different from a purchasing spreadsheet?** Each purchase has a linked request, approval, purchase order, receipt, and invoice. If a supplier bills for ten items and only seven arrive, your team can see the short delivery and check the bill against the order. You can still export spend reports to CSV.
- **What does the lifetime deal cover?** Each lifetime license covers one workspace. Tier 1 ($49) includes 3 seats, 1 location, and 25 purchase orders per month. Tier 2 ($98) includes 5 seats, 2 locations, and 75 orders per month. Tier 3 ($147) includes 10 seats, 3 locations, and 150 orders per month. The owner counts as one seat. Licenses
- **Which tier do I need for custom approvals?** Tier 1 gives you standard approvals. Tiers 2 and 3 let you route requests by spend, cost center, or project, set budgets, and delegate approvals when someone is away.
- **Can suppliers confirm orders and send invoices?** All tiers let you email a purchase order to a supplier. Tiers 2 and 3 also include requests for quotes and a supplier portal where suppliers can view orders, confirm delivery, and submit invoices.
- **Can I track stock and partial deliveries?** You can record a partial delivery on any tier and see what is still due. Tiers 2 and 3 also track stock by location, record movements, and help you draft reorders when supplies run low.
- **Can I upload an invoice from my phone?** Tiers 2 and 3 can read invoice PDFs and JPG, JPEG, or PNG photos. Review the extracted details before confirming a match. Tier 2 includes 25 scans per month and Tier 3 includes 75. Tier 1 supports manual entry and matching without OCR.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 2 | |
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

_Next: read full Q&A with `python3 qa_fetch.py quotarax` then `python3 qa_scan.py quotarax`._
