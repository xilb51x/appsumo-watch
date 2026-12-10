# Sluice  
https://appsumo.com/products/sluice/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-10T12:12:22-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2012-03-07; dates {'start_date': '2026-12-07T12:49:50.588833-06:00', 'end_date': None, 'schema_end_date': '2027-12-10T11:12:21.865128-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $49.0 (Lifetime Deal): Macs with Sluice Pro: 1
- **2 Codes** $98.0 (Lifetime Deal): Macs with Sluice Pro: 2
- **3 Codes** $147.0 (Lifetime Deal): Macs with Sluice Pro: 3

### Pre-fill: overlap and gap
- AppSumo subcategory `dev-utilities` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions mcp but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/1 entry-tier items are No/0. Key: Macs with Sluice Pro: 1
- Vendor health: **2** - 0 reviews; founded 2012-03
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Which Macs does Sluice run on?** macOS 14 Sonoma or later, on Apple silicon and Intel.
- **Can Sluice delete my code or my data?** No. It only removes caches and build output that your tools recreate, and never touches source code, documents or Docker volumes.
- **What happens if a build is running?** Sluice waits until the build is done and cleans afterwards.
- **Which tools does Sluice know?** Xcode, simulators, Docker, Rust, Go, Gradle, npm, Python virtual environments and Expo EAS local builds.
- **Does Sluice need an internet connection?** Only to check the license about once a week. Cleaning works offline.
- **Is there a command line tool?** Yes. Run sluice clean from scripts or let your AI agents call it.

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

_Next: read full Q&A with `python3 qa_fetch.py sluice` then `python3 qa_scan.py sluice`._
