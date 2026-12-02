# Rowvilo  
https://appsumo.com/products/rowvilo/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-02T04:15:14-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 1
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-07-20; dates {'start_date': '2026-12-01T14:04:15.145848-06:00', 'end_date': None, 'schema_end_date': '2027-12-02T02:57:00.844200-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $49.0 (Lifetime Deal): Users: 1; File types: UTF-8 CSV and TSV; Maximum source file: 10 MiB; Data rows per file: 50,000; Columns per file: 100; Local recipes / projects: Within browser storage; Recipe limits: 200 operations / 300 validations; Data export packs: Accepted / rejected / audit; Editable backups: Recipe and project JSON; Languages: English and Spanish; Required paid API: None; Code stacking: Not supported

### Pre-fill: overlap and gap
- AppSumo subcategory `data-reporting` -> capability pool `reporting_data` (capability-pools.md section 21)
- Owned tools in that pool (capabilities.csv): Two Minute Reports [Med] License Tier 3 x1

### Auto-scores (0-5)
- API/webhook/MCP in tier: **1** - Entry tier says: Required paid API: None
- Real limits: **5** - 0/12 entry-tier items are No/0. Key: Users: 1; File types: UTF-8 CSV and TSV; Maximum source file: 10 MiB; Data rows per file: 50,000
- Vendor health: **0** - 0 reviews; founded 2026-07
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Do CSV rows leave my browser?** No. CSV rows are processed in a browser Web Worker; the server handles accounts, license checks and support requests.
- **What are the file limits?** Up to 10 MiB, 50,000 data rows and 100 columns per UTF-8 file. Additional cell, output and processing budgets apply; all maxima cannot necessarily be combined in one job.
- **Does this verify email deliverability?** No. Email validation checks syntax only; Rowvilo does not send email, enrich contacts or verify inboxes.
- **Can I back up my work?** Yes: export recipe JSON and editable project files. Projects include source rows, so keep them private; browser storage is not synchronized.
- **What does lifetime access include?** One Rowvilo Pro account for the lifetime of the product, with the stated limits, included plan updates and support. An online account and entitlement check is required for processing and data export.
- **How does account recovery work?** Save the one-use recovery codes shown at registration. If all are lost, use Forgot password to request support verification; recovery email is not sent automatically.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 1 | |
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

_Next: read full Q&A with `python3 qa_fetch.py rowvilo` then `python3 qa_scan.py rowvilo`._
