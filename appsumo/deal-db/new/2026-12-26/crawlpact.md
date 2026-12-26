# CrawlPact  
https://appsumo.com/products/crawlpact/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-26T06:31:42-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Starter at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 4
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-07-01; dates {'start_date': '2026-12-25T11:05:55.546824-06:00', 'end_date': None, 'schema_end_date': '2027-12-26T04:43:02.672789-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Starter** $49.0 (Lifetime Deal): Saved domains: 1; Automatic monitoring: Monthly; Manual rescans: 2; Audit history: 12 months; Domain groups: No; CSV domain export: No; Batch domain import: Not included; Branded reports: No
- **Portfolio** $99.0 (Lifetime Deal): Saved domains: 5; Automatic monitoring: Monthly; Manual rescans: 5; Audit history: 12 months; Domain groups: No; CSV domain export: No; Batch domain import: Not included; Branded reports: No
- **Pro** $179.0 (Lifetime Deal): Saved domains: 10; Automatic monitoring: Weekly; Manual rescans: 10; Audit history: 24 months; Domain groups: Yes; CSV domain export: Yes; Batch domain import: Up to 10; Branded reports: No
- **Agency** $299.0 (Lifetime Deal): Saved domains: 20; Automatic monitoring: Weekly; Manual rescans: 20; Audit history: 36 months; Domain groups: Yes; CSV domain export: Yes; Batch domain import: Up to 20; Branded reports: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `geo-ai-search-optimization` -> capability pool `seo_keywords` (capability-pools.md section 10)
- Owned tools in that pool (capabilities.csv): Vocable AI [High] License Tier 3 x1; WriterZen [Med] Code-based x1 -> 1 Code; Backlink Repository [Low] Code-based x1; ContextMinds [Low] Code-based x1 -> 1 Code; GetGenie [Low] License Tier 3 x1; Textfocus [Low] Code-based x1 -> Plan 1; VidTechy [Low] License Tier 1 x1; brainer.ceo [Med] Tier 4 (Growth) x1

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions make but the entry-tier list does not confirm it (unverified)
- Real limits: **3** - 3/8 entry-tier items are No/0. Key: Saved domains: 1; Automatic monitoring: Monthly; Manual rescans: 2; Audit history: 12 months
- Vendor health: **0** - 0 reviews; founded 2026-07
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What does lifetime access include?** Your purchase includes the features and limits of your AppSumo tier for its lifetime deal term, plus future updates to its corresponding plan under the partnership agreement.
- **What does an audit tell me?** Each finding shows what the site declares for a crawler and cites the evidence where available; actual visits, compliance and search rankings are outside the audit’s scope.
- **What counts as one saved domain?** Each distinct scheme, host and port uses one slot, so example.com and www.example.com count separately. Starter includes 1 saved origin, Portfolio 5, Pro 10 and Agency 20.
- **How often are saved sites checked, and how long is history kept?** Starter and Portfolio check monthly and keep 12 months of history. Pro checks weekly and keeps 24 months, and Agency checks weekly and keeps 36 months.
- **How many manual rescans can I run?** Each saved origin gets 2 rescans on Starter, 5 on Portfolio, 10 on Pro or 20 on Agency per UTC calendar month. Saving the first audit leaves that allowance intact, and choosing Verify uses one rescan.
- **What’s the difference between simulation and verification?** Scenario Lab evaluates a proposed policy without changing the site; after you deploy a change yourself, Verify checks what the live site serves.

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

_Next: read full Q&A with `python3 qa_fetch.py crawlpact` then `python3 qa_scan.py crawlpact`._
