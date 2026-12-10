# AppDrift  
https://appsumo.com/products/appdrift/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-10T12:10:28-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 1
- Vendor founded: 2025-01-01; dates {'start_date': '2026-12-08T09:35:50.726839-06:00', 'end_date': None, 'schema_end_date': '2027-12-10T11:10:27.961867-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $49.0 (Lifetime Deal): Apps: 3; Tracked keywords: 250; AI tokens at signup: 50; Competitor apps watched: 3
- **2 Codes** $98.0 (Lifetime Deal): Apps: 10; Tracked keywords: 1,000; AI tokens at signup: 50; Competitor apps watched: 10
- **3 Codes** $147.0 (Lifetime Deal): Apps: 25; Tracked keywords: 2,500; AI tokens at signup: 50; Competitor apps watched: 25

### Pre-fill: overlap and gap
- AppSumo subcategory `seo` -> capability pool `seo_keywords` (capability-pools.md section 10)
- Owned tools in that pool (capabilities.csv): Vocable AI [High] License Tier 3 x1; WriterZen [Med] Code-based x1 -> 1 Code; Backlink Repository [Low] Code-based x1; ContextMinds [Low] Code-based x1 -> 1 Code; GetGenie [Low] License Tier 3 x1; Textfocus [Low] Code-based x1 -> Plan 1; VidTechy [Low] License Tier 1 x1; brainer.ceo [Med] Tier 4 (Growth) x1

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/mcp but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/4 entry-tier items are No/0. Key: Apps: 3; Tracked keywords: 250; AI tokens at signup: 50; Competitor apps watched: 3
- Vendor health: **0** - 0 reviews; founded 2025-01
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Are AI tokens included?** No. The deal raises your app, keyword and competitor limits for life. AI features (metadata writing, translation, AI screenshot campaigns) use tokens: every account gets 50 at signup, and you can buy packs in the app (100 for $1.99, 500 for $4.99 or 2,000 for $14.99). Tokens never expire. Manual scr
- **Do I need to connect my store account first?** No. Start with your app's public App Store or Google Play link. Connect App Store Connect or Google Play later if you want to publish changes.
- **Can I review the AI writing before it goes live?** Yes. Generated copy and translations are drafts you can edit. Review the wording, check store limits, and choose when to publish, or use your own copy.
- **Which stores and languages are supported?** AppDrift supports the Apple App Store and Google Play, with metadata translation into 60+ languages. Available fields depend on the store.
- **Will this guarantee more downloads?** No. Rankings and downloads depend on your app, market, competition, and store behavior. AppDrift helps you research keywords and track changes, not forecast downloads.
- **Does AppDrift run A/B tests?** Not randomized ones. You can compare two metadata versions over successive tracking periods: you apply each version yourself and AppDrift compares the tracked keyword rankings. It is an observational comparison, not a randomized conversion experiment.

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

_Next: read full Q&A with `python3 qa_fetch.py appdrift` then `python3 qa_scan.py appdrift`._
