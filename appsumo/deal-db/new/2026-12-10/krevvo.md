# Krevvo  
https://appsumo.com/products/krevvo/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-10T12:11:28-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $39.0 (Plus price on listing: $35.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 1
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-02-19; dates {'start_date': '2026-12-07T08:56:25.274157-06:00', 'end_date': None, 'schema_end_date': '2027-12-10T11:11:28.023803-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $39.0 (Lifetime Deal): Batch export size: All placements, no free-plan limit; Browser profiles: Up to 3; Future spec updates: Yes; Ad platforms covered: 9; Ad placements: 20; Custom sizes: Yes; Safe-area and platform UI: Yes; Pre-flight checks: Yes; Contact sheet, spec JSON: Yes; Lifetime access: Yes; 60-day refund: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `design-tools` -> capability pool `image_gen` (capability-pools.md section 2)
- Owned tools in that pool (capabilities.csv): Followr [High] Code-based x10 -> 10 Codes; Followr Studio [High] License Tier 3 x1; MagicFit [High] License Tier 4 x1; NinjaTools [High] License Tier 2 x2; Airbrush [Med] Code-based x1; Depositphotos [Med] Code-based x1 -> 1 Code; PhotoGPT AI [Med] License Tier 3 x1; SUPERMACHINE [Med] Code-based x2 -> Plan 1; Generated Photos [Low] Code-based x1; MarkupGo [High] Plan 3 (Code-based x3 -> 3 Codes)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/11 entry-tier items are No/0. Key: Batch export size: All placements, no free-plan limit; Browser profiles: Up to 3; Ad platforms covered: 9; Ad placements: 20
- Vendor health: **0** - 0 reviews; founded 2026-02
- Price/budget fit: **3** - Entry $39 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Is my creative uploaded anywhere?** No. Images and projects are stored in your browser's IndexedDB. The only network call is licence activation, which sends the code, optional email, and a local device ID to the Krevvo licence server. It never receives your creative.
- **Does it work offline?** Yes. After the first load or after installing, the app shell and spec pack are cached by a service worker. Activation needs a connection once; after that, the studio and exports work offline.
- **What exactly is free?** Preview mode includes the full studio: every placement, safe-area preview, keep-clear zone, Smart fit, custom sizes, pre-flight, and export. The only limit is three placements per export batch. There is no watermark.
- **How do AppSumo codes work?** Paste the code from your AppSumo receipt at the redemption page. Krevvo verifies it once, stores a lifetime token in this browser, and unlocks full batch exports. One code covers up to three browser profiles.
- **Can I install it on Windows and macOS?** Yes. On Windows, install from Chrome, Edge, or Brave and launch from the Start Menu. On macOS, use Chrome or Edge, or Safari's File -> Add to Dock. Linux works the same way in a Chromium browser.
- **Does Krevvo use AI?** No. Smart fit is deterministic geometry, not a model. The same source, zones, and placement always produce the same result, which is what you want when the output has to pass a brand review.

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

_Next: read full Q&A with `python3 qa_fetch.py krevvo` then `python3 qa_scan.py krevvo`._
