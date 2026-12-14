# DeepClean  
https://appsumo.com/products/deepclean/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-13T21:35:10-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $39.0 (Plus price on listing: $35.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 2
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2018-03-01; dates {'start_date': '2026-12-13T11:01:06.097290-06:00', 'end_date': None, 'schema_end_date': '2027-12-13T19:57:01.562080-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $39.0 (Lifetime Deal): Macs activated: 1 Mac
- **2 Codes** $78.0 (Lifetime Deal): Macs activated: 2 Macs

### Pre-fill: overlap and gap
- AppSumo subcategory `dev-utilities` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **0** - No API, webhook or MCP mentioned for this deal
- Real limits: **5** - 0/1 entry-tier items are No/0. Key: Macs activated: 1 Mac
- Vendor health: **2** - 0 reviews; founded 2018-03
- Price/budget fit: **3** - Entry $39 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What is System Data on a Mac, and why is it so large?** System Data is the catch-all category macOS uses for everything it cannot file under Apps, Documents, or Photos: app caches, logs, developer tools such as Xcode and Docker, package manager caches, saved app state, virtual memory, and local snapshots. On a Mac used for development it commonly grows p
- **Can I scan my Mac for free?** Yes. Download DeepClean, grant Full Disk Access, and run the full scan. You see everything it finds, grouped by category with a Safe, Review, or Caution rating. No account, no card, no time limit.
- **Is it safe to delete what DeepClean finds?** Every item carries a Safe, Review, or Caution rating and a short note on what it is and what happens if it is removed. Nothing is deleted until you select it, and Caution items are never included in bulk selection. Removed items go to the Trash rather than being erased, and Delete History records wh
- **What is free, and what needs a license?** Scanning and the full results are free, with no time limit. Unlimited cleanup is a one-time purchase of $39. Nothing expires and there is no countdown.
- **How much does DeepClean cost?** Unlimited cleanup is a one-time purchase of $39 for one Mac. There is no subscription, and every future update is free for life.
- **Is DeepClean safe to download?** Yes. DeepClean is signed with an Apple Developer ID and notarized by Apple, meaning Apple scanned it for malicious software before release. DeepClean is sold directly from this site, not through the Mac App Store.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 0 | |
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

_Next: read full Q&A with `python3 qa_fetch.py deepclean` then `python3 qa_scan.py deepclean`._
