# WhatScales  
https://appsumo.com/products/whatscales/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-20T06:31:54-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Starter at $99.0 (Plus price on listing: $89.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-11-13; dates {'start_date': '2026-12-19T21:55:19.035749-06:00', 'end_date': None, 'schema_end_date': '2027-12-20T05:31:54.312787-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Starter** $99.0 (Lifetime Deal): MCP & API credits a month: 10,000; Competitor brands tracked: 10; Team seats: 1; Brand profiles: 1; AI ad analyses a month: 150; Format playbooks: No; Creators + emails: No
- **Pro** $198.0 (Lifetime Deal): MCP & API credits a month: 100,000; Competitor brands tracked: 30; Team seats: 3; Brand profiles: 3; AI ad analyses a month: 500; Format playbooks: Yes; Creators + emails: Yes
- **Agency** $297.0 (Lifetime Deal): MCP & API credits a month: 500,000; Competitor brands tracked: 100; Team seats: 5; Brand profiles: 10; AI ad analyses a month: 2,000; Format playbooks: Yes; Creators + emails: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `paid-ads-retargeting` -> capability pool `ads_mgmt` (capability-pools.md section 18)
- Owned tools in that pool (capabilities.csv): Adsby [Low] License Tier 1 x1; Adscook [Low] License Tier 2 x1; Fraud Blocker [Low] License Tier 3 x1; SpeedPPC [Low] License Tier 1 x1

### Auto-scores (0-5)
- API/webhook/MCP in tier: **5** - Entry tier lists: MCP & API credits a month: 10,000
- Real limits: **4** - 2/7 entry-tier items are No/0. Key: MCP & API credits a month: 10,000; Competitor brands tracked: 10; Team seats: 1; Brand profiles: 1
- Vendor health: **0** - 0 reviews; founded 2026-11
- Price/budget fit: **2** - Entry $99 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Is this really lifetime access?** Yes. You pay once and keep every feature in your tier for good, including future updates to those features.
- **Why not just use Meta's free Ad Library?** The Ad Library lists every ad a brand runs and says nothing about which ones it keeps paying for. WhatScales records each ad's rank inside its brand every day, tags its format and angle, and lets you browse brands by niche without knowing their names.
- **Does it show ad spend or ROAS?** No. Meta publishes neither, so any figure would be a guess. You get the public signals that exist, recorded daily: an ad's rank among its brand's live ads, days running, copies of the same creative and the brand's site traffic.
- **Which platforms does it cover?** Facebook and Instagram ads, with filters by niche, media, language and country. TikTok is limited today to TikTok Shop videos for a first set of brands, with wider coverage on the roadmap.
- **Where does the data come from, and do I connect an ad account?** Public sources only: Meta's Ad Library, brands' own stores and reviews, and website traffic estimates. You never connect an ad account, and every tracked brand is refreshed once a day.
- **What counts as a tracked brand, and can I swap brands?** A tracked brand is one competitor website, followed every day. Browsing and searching the brands already in WhatScales uses no slot, and removing a brand frees its slot for another.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 5 | |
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

_Next: read full Q&A with `python3 qa_fetch.py whatscales` then `python3 qa_scan.py whatscales`._
