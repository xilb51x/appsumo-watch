# CCToolify  
https://appsumo.com/products/cctoolify/

**Why in this batch:** RADAR (labs); price $19.0 -> $14.0; Plus price $17.1 -> $12.6; tiers [['1 Code', 19.0], ['2 Codes', 38.0], ['3 Codes', 57.0]] -> [['1 Code', 14.0], ['2 Codes', 28.0], ['3 Codes', 42.0]]  
**Fetched:** 2026-12-14T06:31:32-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $14.0 (Plus price on listing: $12.6)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-08-13; dates {'start_date': '2026-12-02T01:54:56.961921-06:00', 'end_date': None, 'schema_end_date': '2027-12-14T05:31:31.670144-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $14.0 (Lifetime Deal): license key(s): 1; Macs activated: 2
- **2 Codes** $28.0 (Lifetime Deal): license key(s): 2; Macs activated: 4
- **3 Codes** $42.0 (Lifetime Deal): license key(s): 3; Macs activated: 6

### Pre-fill: overlap and gap
- AppSumo subcategory `dev-utilities` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/2 entry-tier items are No/0. Key: license key(s): 1; Macs activated: 2
- Vendor health: **0** - 0 reviews; founded 2026-08
- Price/budget fit: **4** - Entry $14 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Is this really lifetime access?** Yes. You pay once and keep every feature, including future updates.
- **How many Macs can I use it on?** Each code gives you one license for 2 Macs; stack up to 3 codes for 6 Macs.
- **What does CCToolify delete?** Only developer caches and build leftovers that your tools recreate when needed, and only after you review them. Items go to the Trash instead of being deleted outright.
- **Which macOS versions are supported?** macOS 15 Sequoia or later, on Apple Silicon and Intel Macs.
- **Why does it ask for Full Disk Access?** Developer caches live in protected Library folders, so CCToolify needs Full Disk Access to measure them.
- **Do I need Network blocking to use the cleaner?** No. Network uses a macOS network extension you approve once; Disk Space and Ports work without it.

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
| Price/budget fit | 10 | 4 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py cctoolify` then `python3 qa_scan.py cctoolify`._
