# Jumrex - Duty & Tax Calculator  
https://appsumo.com/products/jumrex-duty-tax-calculator/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-10T12:11:20-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-06-03; dates {'start_date': '2026-12-09T08:31:45.190710-06:00', 'end_date': None, 'schema_end_date': '2027-12-10T11:11:19.643842-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $49.0 (Lifetime Deal): Monthly quotes: 3.000; Support: E-mail; Rate limit/key: 3 req/s; Overage: Not available
- **2 Codes** $98.0 (Lifetime Deal): Monthly quotes: 10.000; Support: E-mail; Rate limit/key: 5 req/s; Overage: Not available
- **3 Codes** $147.0 (Lifetime Deal): Monthly quotes: 20.000; Support: Priority e-mail; Rate limit/key: 10 req/s; Overage: Not available

### Pre-fill: overlap and gap
- AppSumo subcategory `online-stores` -> capability pool `landing_pages` (capability-pools.md section 14)
- Owned tools in that pool (capabilities.csv): FlexiFunnels [High] License Tier 4 x1; Pagemaker [High] License Tier 3 x1; Claritee [Low] Code-based x1 -> 1 Code

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/4 entry-tier items are No/0. Key: Monthly quotes: 3.000; Support: E-mail; Rate limit/key: 3 req/s; Overage: Not available
- Vendor health: **0** - 0 reviews; founded 2026-06
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What counts as a quote?** One successful POST /v1/landed-cost request, however many items it has (up to 500), and every calculation in the website calculator. Requests rejected for invalid input are not counted.
- **What happens when I reach my limit?** The API answers 429 with the code quota_exceeded until the 1st of the next month (UTC); the dashboard shows how close you are. On a paid plan, tell us before you get there and we raise the limit, with extra quotes at the plan's overage rate.
- **How accurate are the results?** Every calculation follows the destination's published tariff and rules, line by line, and is checked against more than 8,000 reference cases. The customs authority makes the final assessment, so each result says where it is approximate.
- **Can I change plans later?** Yes, up or down at any time. Upgrades apply immediately; your keys and usage history stay the same.
- **Do you offer a discount for yearly billing?** Yes: paying yearly costs about 20% less than paying monthly on Growth and Scale.
- **Which destinations does Jumrex cover?** 68 destinations including the European Union (27 countries), the UK, the US, Canada, the Gulf (GCC, 6 countries) and 31 more markets including Switzerland, Norway, the Balkans, the EAEU, Japan, Korea and Australia.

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

_Next: read full Q&A with `python3 qa_fetch.py jumrex-duty-tax-calculator` then `python3 qa_scan.py jumrex-duty-tax-calculator`._
