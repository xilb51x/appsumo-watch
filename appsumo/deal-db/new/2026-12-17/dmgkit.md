# DMGKit  
https://appsumo.com/products/dmgkit/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-17T06:31:36-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: DMGKit at $20.0 (Plus price on listing: $18.0)
- Refund window: 60 days; redeem within: 60 days; max stack: 1
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2025-09-08; dates {'start_date': '2026-12-16T20:24:58.831183-06:00', 'end_date': None, 'schema_end_date': '2027-12-17T05:31:36.048810-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **DMGKit** $20.0 (Lifetime Deal): Sign, notarize & staple: Yes; Notarization by Apple: Yes; DMG and PKG support: Yes; Distribution with purple: Yes; Full trust report: Yes; Trust score: Yes; Visual DMG designer: Yes; Reusable templates: Yes; Legal document workflow: Yes; Sparkle 2 appcast: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `dev-utilities` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **0** - No API, webhook or MCP mentioned for this deal
- Real limits: **5** - 0/10 entry-tier items are No/0. Key: Sign, notarize & staple: Yes; Notarization by Apple: Yes; DMG and PKG support: Yes; Distribution with purple: Yes
- Vendor health: **0** - 0 reviews; founded 2025-09
- Price/budget fit: **4** - Entry $20 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Who is DMGKit for?** DMGKit is for Mac developers shipping direct downloads outside the Mac App Store who want a more visual, repeatable release workflow.
- **Is it a subscription?** No. DMGKit is a one-time purchase of $24.99 USD for a lifetime license.
- **Do I need an Apple Developer account?** You can design an installer without one. Signing and notarization require valid Apple Developer credentials, certificates, and the appropriate signing identity.
- **Can I make a PKG instead of a DMG?** Yes. Use the DMG / PKG switch on the home screen.
- **What is CLIKit?** A free command-line tool built on the same engine as DMGKit. It signs, builds the DMG or PKG, notarizes, staples and checks your release from Terminal, scripts and CI.
- **What does DMGKit Inspector do?** It tells you whether a DMG or PKG can be trusted before you open it: who signed it, whether Apple notarized it, whether Gatekeeper accepts it and, for packages, whether it runs installer scripts with risky commands. You get a trust score with every check explained.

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

_Next: read full Q&A with `python3 qa_fetch.py dmgkit` then `python3 qa_scan.py dmgkit`._
