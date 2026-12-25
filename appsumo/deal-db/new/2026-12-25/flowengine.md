# FlowEngine  
https://appsumo.com/products/flowengine/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-25T06:31:49-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Lifetime Tier 1 at $59.0 (Plus price on listing: $53.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-03-07; dates {'start_date': '2026-12-25T04:51:07.525822-06:00', 'end_date': None, 'schema_end_date': '2027-12-25T05:30:46.849553-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Lifetime Tier 1** $59.0 (Lifetime Deal): Apps: 2; Screens per app: 20; Team members: 5; Publishes a month: 10; Phone builds a month: 2
- **Lifetime Tier 2** $149.0 (Lifetime Deal): Apps: 8; Screens per app: 60; Team members: 20; Publishes a month: 40; Phone builds a month: 5
- **Lifetime Tier 3** $299.0 (Lifetime Deal): Apps: 30; Screens per app: 200; Team members: 100; Publishes a month: 200; Phone builds a month: 15

### Pre-fill: overlap and gap
- AppSumo subcategory `app-directory-builders` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **0** - No API, webhook or MCP mentioned for this deal
- Real limits: **5** - 0/5 entry-tier items are No/0. Key: Apps: 2; Screens per app: 20; Team members: 5; Publishes a month: 10
- Vendor health: **0** - 0 reviews; founded 2026-03
- Price/budget fit: **3** - Entry $59 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Is this really lifetime access?** Yes. You pay once and keep the limits of your tier for as long as FlowEngine exists.
- **Do I need to know how to code?** No. You arrange screens by hand or describe what you want, and buttons, data and sign-in are set up in plain language.
- **Is the AI included?** You connect your own OpenAI account, or use FlowEngine from inside ChatGPT. You can also buy credits in FlowEngine.
- **What do I need to publish in the app stores?** Your own Apple and Google developer accounts, which those companies charge for. FlowEngine guides you through connecting them.
- **What happens when I reach a monthly limit?** Your live app keeps working. You can wait for the next month, choose a higher tier, or buy credits for one more publish or build.
- **Can I take my app with me?** Yes. You can download the source code of your app, and keep its records in your own MongoDB database.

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

_Next: read full Q&A with `python3 qa_fetch.py flowengine` then `python3 qa_scan.py flowengine`._
