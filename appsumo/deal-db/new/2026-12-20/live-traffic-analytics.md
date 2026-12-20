# Live Traffic Analytics  
https://appsumo.com/products/live-traffic-analytics/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-20T06:31:44-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Single Site at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-07-01; dates {'start_date': '2026-12-19T12:20:31.055385-06:00', 'end_date': None, 'schema_end_date': '2027-12-20T05:31:43.841386-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Single Site** $49.0 (Lifetime Deal): WordPress sites: 1
- **5 Sites** $79.0 (Lifetime Deal): WordPress sites: 5
- **Unlimited Sites** $129.0 (Lifetime Deal): WordPress sites: Unlimited

### Pre-fill: overlap and gap
- AppSumo subcategory `website-analytics` -> capability pool `seo_keywords` (capability-pools.md section 10)
- Owned tools in that pool (capabilities.csv): Vocable AI [High] License Tier 3 x1; WriterZen [Med] Code-based x1 -> 1 Code; Backlink Repository [Low] Code-based x1; ContextMinds [Low] Code-based x1 -> 1 Code; GetGenie [Low] License Tier 3 x1; Textfocus [Low] Code-based x1 -> Plan 1; VidTechy [Low] License Tier 1 x1; brainer.ceo [Med] Tier 4 (Growth) x1

### Auto-scores (0-5)
- API/webhook/MCP in tier: **0** - No API, webhook or MCP mentioned for this deal
- Real limits: **5** - 0/1 entry-tier items are No/0. Key: WordPress sites: 1
- Vendor health: **0** - 0 reviews; founded 2026-07
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Do I need a Google Analytics account?** No. Live Traffic Analytics stores its records in your WordPress database and does not send visitor page views to a separate analytics service.
- **Will it slow down my site?** It is built for lightweight tracking, with indexed date-range queries, active-tab loading and configurable retention. Capacity still depends on your hosting, so test on very busy sites.
- **Can it detect bots?** Yes. It uses user-agent checks and suspicious request pattern scoring to show your bot ratio. Pro adds named bots such as Googlebot, GPTBot and AhrefsBot.
- **Does it track wp-admin visits?** No. The tracker skips admin requests and other noisy request types where possible, so your reports stay focused on real visitors.
- **Can I export my reports?** Yes, with Pro. Go to Traffic Analytics, Settings, Export analytics and choose PDF with charts and tables or CSV with the underlying values.
- **Is Live Traffic Analytics a Google Analytics alternative?** It gives you real-time visitor reports inside WordPress without a Google Analytics account. Records are stored in your own database. It focuses on on-site traffic reporting rather than every feature of a large analytics platform.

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
| Price/budget fit | 10 | 3 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py live-traffic-analytics` then `python3 qa_scan.py live-traffic-analytics`._
