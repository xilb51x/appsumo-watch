# QueryTroll  
https://appsumo.com/products/querytroll/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-23T06:32:04-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Solo / Startup at $99.0 (Plus price on listing: $89.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-12-18; dates {'start_date': '2026-12-22T19:49:55.512364-06:00', 'end_date': None, 'schema_end_date': '2027-12-23T05:32:04.118000-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Solo / Startup** $99.0 (Lifetime Deal): Repos & dev seats: 1 repo · 3 devs; Multi-repo templates: No; Support & rights: Email
- **Team** $199.0 (Lifetime Deal): Repos & dev seats: 5 repos · 15 devs; Multi-repo templates: Yes; Support & rights: Priority
- **Agency** $349.0 (Lifetime Deal): Repos & dev seats: 25 repos · unlimited; Multi-repo templates: Yes; Support & rights: Priority + clients

### Pre-fill: overlap and gap
- AppSumo subcategory `dev-utilities` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api but the entry-tier list does not confirm it (unverified)
- Real limits: **4** - 1/3 entry-tier items are No/0. Key: Repos & dev seats: 1 repo · 3 devs; Multi-repo templates: No; Support & rights: Email
- Vendor health: **0** - 0 reviews; founded 2026-12
- Price/budget fit: **2** - Entry $99 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What does QueryTroll actually check?** It compares dbt models against local Snowflake or BigQuery metadata, reading SQL without executing it, to flag changes that could blow up warehouse costs, like a missing incremental filter or a Cartesian join.
- **Does QueryTroll need warehouse credentials?** No. The GitHub Action runs 100% locally on your runner with zero outbound API calls and zero warehouse credentials.
- **What's the difference between Free and Founding Team?** Free reports the top 3 findings for one repository per run and always exits 0. Founding Team blocks merges on BLOCK-rated findings or budget overruns, across unlimited repos, and adds a monthly CFO savings CSV.
- **Can I calibrate estimates with my own table sizes?** Yes. Export Snowflake or BigQuery table stats with the provided SQL scripts, save them as a JSON array, and pass them with --table-stats for a calibrated estimate.
- **What happens when a BLOCK finding is detected?** In Team or Scale enforce mode, a BLOCK verdict exits with code 2, which can be wired into branch protection to stop the merge.
- **How does offline AppSumo license redemption work?** Click Activate now in your AppSumo account to claim your cryptographically signed RSA-SHA256 lifetime offline license (entitlement.json + .sig). Lifetime access never expires and requires no annual renewal, key refresh, or phone-home API calls.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 2 | |
| Real limits | 10 | 4 | |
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

_Next: read full Q&A with `python3 qa_fetch.py querytroll` then `python3 qa_scan.py querytroll`._
