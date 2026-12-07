# SweepDisk  
https://appsumo.com/products/sweepdisk/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-07T06:31:37-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $19.0 (Plus price on listing: $17.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 1
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-11-17; dates {'start_date': '2026-12-06T13:36:08.065337-06:00', 'end_date': None, 'schema_end_date': '2027-12-07T05:31:36.913078-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $19.0 (Lifetime Deal): Dev cache cleaners: Yes; App uninstaller: Yes; Large/duplicate files: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `dev-utilities` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **0** - No API, webhook or MCP mentioned for this deal
- Real limits: **5** - 0/3 entry-tier items are No/0. Key: Dev cache cleaners: Yes; App uninstaller: Yes; Large/duplicate files: Yes
- Vendor health: **0** - 0 reviews; founded 2026-11
- Price/budget fit: **4** - Entry $19 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Is the Native Menu Bar Monitor really included in the Free Edition?** Yes. Pinning CPU, GPU, RAM, SSD health, temperature, and battery items in the menu bar is completely free with no trial limit or subscription.
- **Does SweepDisk work on Intel Macs or older macOS versions?** SweepDisk requires macOS 15 (Sequoia) or later on Apple Silicon (arm64). Intel Macs and older macOS versions are not supported.
- **Why does SweepDisk ask for Full Disk Access?** macOS protects folders inside ~/Library/Containers, Application Support, and Mail/Safari caches behind TCC. Full scanning works best with Full Disk Access enabled, and SweepDisk stays read-only until you confirm cleanup.
- **Is SweepDisk Pro a subscription?** No. SweepDisk Pro is a one-time payment (regularly $29 USD, available on AppSumo for $19 USD). It covers up to 2 Macs and includes all 1.x updates with no recurring fees.
- **Does license verification require constant internet access?** Internet access is needed once when activating or deactivating your key. Afterward, your license is cached in macOS Keychain and stays active even when offline.
- **What is your refund policy?** Purchases made through AppSumo are backed by AppSumo's 60-day money-back guarantee. If SweepDisk Pro does not fit your workflow, you can request a refund directly from your AppSumo account within 60 days of purchase.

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
| Price/budget fit | 10 | 4 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py sweepdisk` then `python3 qa_scan.py sweepdisk`._
