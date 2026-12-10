# Crawlivio  
https://appsumo.com/products/crawlivio/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-10T12:10:49-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 1
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-06-14; dates {'start_date': '2026-12-09T04:11:23.938996-06:00', 'end_date': None, 'schema_end_date': '2027-12-10T11:10:49.373281-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $49.0 (Lifetime Deal): Owner accounts: 1; Projects: 10; Pages per audit: 200; Saved audits per project: 10; Stored audit findings: 200 MiB; Active crawls per owner: 1; Stored review tasks: 10,000

### Pre-fill: overlap and gap
- AppSumo subcategory `seo` -> capability pool `seo_keywords` (capability-pools.md section 10)
- Owned tools in that pool (capabilities.csv): Vocable AI [High] License Tier 3 x1; WriterZen [Med] Code-based x1 -> 1 Code; Backlink Repository [Low] Code-based x1; ContextMinds [Low] Code-based x1 -> 1 Code; GetGenie [Low] License Tier 3 x1; Textfocus [Low] Code-based x1 -> Plan 1; VidTechy [Low] License Tier 1 x1; brainer.ceo [Med] Tier 4 (Growth) x1

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/7 entry-tier items are No/0. Key: Owner accounts: 1; Projects: 10; Pages per audit: 200; Saved audits per project: 10
- Vendor health: **0** - 0 reviews; founded 2026-06
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What does the sample show?** An original synthetic Juniper Studio website with a baseline and a corrected version. You can inspect findings and compare the results. It is not a real customer case study.
- **Can I audit any website?** Use only public websites you own or are authorized to audit. Crawls stay on the same origin and respect robots rules and the documented resource limits.
- **Does Crawlivio render JavaScript?** No. It checks the HTML returned by HTTP. Content that exists only after JavaScript runs is outside the evaluated scope.
- **Does marking a task reviewed resolve it?** No. Review status organizes your work. A later successful technical check is needed before a finding can be classified as resolved.
- **What can I export?** Standalone HTML, CSV, and JSON reports. Crawlivio does not currently export PDF reports.
- **Do I need separate hosting or a paid third-party API?** No. Crawlivio provides the hosted service for the included core. You do not need to buy your own domain, hosting or a paid third-party API subscription. The purchased Studio plan remains subject to its published project, page, audit, storage and concurrency limits.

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

_Next: read full Q&A with `python3 qa_fetch.py crawlivio` then `python3 qa_scan.py crawlivio`._
