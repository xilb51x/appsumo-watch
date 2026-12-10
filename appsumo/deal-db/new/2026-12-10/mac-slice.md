# Mac Slice  
https://appsumo.com/products/mac-slice/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-10T12:11:37-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $12.0 (Plus price on listing: $10.8)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-10-07; dates {'start_date': '2026-12-09T13:02:40.600864-06:00', 'end_date': None, 'schema_end_date': '2027-12-10T11:11:37.044492-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $12.0 (Lifetime Deal): Mac activations: 1 Mac
- **2 Codes** $24.0 (Lifetime Deal): Mac activations: 2 Macs, one key
- **3 Codes** $36.0 (Lifetime Deal): Mac activations: 3 Macs, one key

### Pre-fill: overlap and gap
- AppSumo subcategory `dev-utilities` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **0** - No API, webhook or MCP mentioned for this deal
- Real limits: **5** - 0/1 entry-tier items are No/0. Key: Mac activations: 1 Mac
- Vendor health: **0** - 0 reviews; founded 2026-10
- Price/budget fit: **4** - Entry $12 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **How do I free up space on my Mac?** Run Mac Slice to map your drive, then clear Xcode DerivedData, node_modules, npm, Homebrew and CocoaPods caches, logs and app leftovers. Selected items move to Trash first.
- **Is it safe to delete Xcode DerivedData?** DerivedData holds build caches that Xcode rebuilds automatically, and Mac Slice tags it Safe and moves it to Trash.
- **Does Mac Slice work on Apple Silicon and Intel?** Yes. One universal download runs natively on Apple Silicon (M1 to M5) and Intel Macs with macOS 13 or later.
- **Is Mac Slice a subscription?** No. Mac Slice Pro is a one-time purchase with no renewal.
- **How do I remove app leftovers after uninstalling an app?** Leftover Cleanup lists orphaned support folders, preferences and caches with sizes, and moves the ones you select to Trash.
- **Can I strip Intel code from apps on Apple Silicon?** Yes. Arch Stripper removes unused x86_64 code from universal apps and keeps app signatures intact, after making a backup.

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

_Next: read full Q&A with `python3 qa_fetch.py mac-slice` then `python3 qa_scan.py mac-slice`._
