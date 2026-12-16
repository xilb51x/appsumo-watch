# ShelfDepth  
https://appsumo.com/products/shelfdepth/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-16T00:09:19-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Lite at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 5
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 1
- Vendor founded: 2026-10-05; dates {'start_date': '2026-12-15T07:42:43.801625-06:00', 'end_date': None, 'schema_end_date': '2027-12-15T23:09:18.759169-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Lite** $49.0 (Lifetime Deal): Catalog records / 7 days: 25,000; Catalog records / 5 hours: 5,000; Change events / 7 days: 50,000; Live checks / 7 days: 250; Tracked stores: 5; Tracked store refresh: Daily; Price and stock monitors: 5; Rows per export: 1,000; Price history: 90 days; API requests per minute: 120
- **Solo & Agents** $199.0 (Lifetime Deal): Catalog records / 7 days: 100,000; Catalog records / 5 hours: 15,000; Change events / 7 days: 200,000; Live checks / 7 days: 1,000; Tracked stores: 25; Tracked store refresh: Daily; Price and stock monitors: 25; Rows per export: 5,000; Price history: 90 days; API requests per minute: 300
- **Scale & Fleet** $499.0 (Lifetime Deal): Catalog records / 7 days: 1,500,000; Catalog records / 5 hours: 100,000; Change events / 7 days: 3,000,000; Live checks / 7 days: 10,000; Tracked stores: 250; Tracked store refresh: Every 6 hours; Price and stock monitors: 250; Rows per export: 50,000; Price history: 365 days; API requests per minute: 1,200
- **Platform** $999.0 (Lifetime Deal): Catalog records / 7 days: 15,000,000; Catalog records / 5 hours: No 5-hour limit; Change events / 7 days: 30,000,000; Live checks / 7 days: 100,000; Tracked stores: 250; Tracked store refresh: Every 6 hours; Price and stock monitors: 250; Rows per export: 50,000; Price history: 365 days; API requests per minute: 3,000
- **Platform Unlimited** $1999.0 (Lifetime Deal): Catalog records / 7 days: Unlimited; Catalog records / 5 hours: Unlimited; Change events / 7 days: Unlimited; Live checks / 7 days: Unlimited; Tracked stores: 250; Tracked store refresh: Every 6 hours; Price and stock monitors: 250; Rows per export: 50,000; Price history: 365 days; API requests per minute: 3,000

### Pre-fill: overlap and gap
- AppSumo subcategory `sales-outreach` -> capability pool `lead_data` (capability-pools.md section 8)
- Owned tools in that pool (capabilities.csv): Influencify [Low] License Tier 1 x1; LeadRocks [Low] Code-based x1 -> 1 Code
- **NO-GO hint:** text matches a ruled-out category (reviews/reputation, done-for-you, lead lists, SEO reports). Default Skip.

### Auto-scores (0-5)
- API/webhook/MCP in tier: **5** - Entry tier lists: API requests per minute: 120
- Real limits: **5** - 0/10 entry-tier items are No/0. Key: Catalog records / 7 days: 25,000; Catalog records / 5 hours: 5,000; Change events / 7 days: 50,000; Live checks / 7 days: 250
- Vendor health: **0** - 0 reviews; founded 2026-10
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Is this really lifetime access?** Yes. You pay once and keep every feature and allowance in your tier, including future updates to those features.
- **What happens when I reach my allowance?** Calls that return data are refused with the time you can retry, until the rolling window has room again: what you used more than 5 hours or 7 days ago comes back on its own. Counts, coverage and the store list never use your allowance.
- **What counts as a catalog record?** Each product, offer or row a call returns counts one, and empty results or failed calls count nothing. A full store business profile or company lookup counts one record.
- **Does every tier include contacts and decision makers?** Yes. Every tier includes store business profiles, the company behind each store and its decision makers, with work emails and phone numbers where we hold them.
- **How fresh is the data?** Stores you track are re-checked daily, or every 6 hours on Scale & Fleet and above. Every other store in the index is re-checked weekly.
- **Can I get my data out?** Yes. Search results and store lists export to CSV or JSON Lines, and everything is available over the REST API.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 5 | |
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

_Next: read full Q&A with `python3 qa_fetch.py shelfdepth` then `python3 qa_scan.py shelfdepth`._
