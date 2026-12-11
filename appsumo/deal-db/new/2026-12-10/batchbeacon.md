# BatchBeacon  
https://appsumo.com/products/batchbeacon/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-10T23:34:15-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 computer at $89.0 (Plus price on listing: $80.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2025-11-01; dates {'start_date': '2026-12-10T18:01:39.460994-06:00', 'end_date': None, 'schema_end_date': '2027-12-10T22:23:24.251134-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 computer** $89.0 (Lifetime Deal): Computers: 1; Webhooks: No; Client templates: No
- **3 computers** $179.0 (Lifetime Deal): Computers: 3; Webhooks: Yes; Client templates: No
- **10 computers** $269.0 (Lifetime Deal): Computers: 10; Webhooks: Yes; Client templates: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `workflow-automation` -> capability pool `automation_glue` (capability-pools.md section 20)
- Owned tools in that pool (capabilities.csv): Activepieces [Med] License Tier 3 x1; ZeroWork [Med (High once hosted)] License Tier 3 x1; Twidget.io [Med] Business Plan (Code-based x3 -> 3 Codes)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **1** - Entry tier says: Webhooks: No
- Real limits: **2** - 2/3 entry-tier items are No/0. Key: Computers: 1; Webhooks: No; Client templates: No
- Vendor health: **0** - 0 reviews; founded 2025-11
- Price/budget fit: **2** - Entry $89 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Do I need to pay for AI on top of BatchBeacon?** Only if you choose a paid provider. You pay OpenAI, Anthropic, Google or OpenRouter directly at their prices, usually cents per hundred rows with small models, and your spending limit stops runs before they go over. Free options include local models with Ollama and the free tiers some providers offe
- **Is there a desktop app?** BatchBeacon runs in your browser today with nothing to install. Desktop apps for Windows, Mac and Linux are on the way and will use the same licence at no extra cost. The desktop apps add scheduled runs.
- **Where is my data stored?** In your own browser on your own computer. Your files, results and API keys are not uploaded to BatchBeacon's servers. When a workflow reads a web page, the page is fetched through their server so your browser can read it, and is not stored.
- **What does "lifetime" mean?** Pay once and keep using BatchBeacon, including updates, for as long as the product is offered. No subscription.
- **Can I scrape any website?** BatchBeacon reads public pages only, follows each site's robots.txt, and limits how fast it reads any one site. You're responsible for using what you collect lawfully and respecting each site's terms.
- **How do I get help?** Message on WhatsApp or email paul@outboundzero.com. On average, a real person replies within 2 hours; overnight messages are answered by 10 a.m. Atlantic.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 1 | |
| Real limits | 10 | 2 | |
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

_Next: read full Q&A with `python3 qa_fetch.py batchbeacon` then `python3 qa_scan.py batchbeacon`._
