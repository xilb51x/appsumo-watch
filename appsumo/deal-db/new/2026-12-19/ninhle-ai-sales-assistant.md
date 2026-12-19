# Ninhle AI Sales Assistant  
https://appsumo.com/products/ninhle-ai-sales-assistant/

**Why in this batch:** RADAR (labs); price $39.0 -> $25.0; Plus price $35.1 -> $22.5; tiers [['Single Store', 39.0], ['Growth', 79.0], ['Agency', 89.0]] -> [['Single Store', 25.0], ['Growth', 79.0], ['Agency', 89.0]]  
**Fetched:** 2026-12-19T06:32:28-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Single Store at $25.0 (Plus price on listing: $22.5)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2011-03-04; dates {'start_date': '2026-12-18T05:05:27.063440-06:00', 'end_date': None, 'schema_end_date': '2027-12-19T05:32:27.969987-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Single Store** $25.0 (Lifetime Deal): Stores you can use it on: 1 store; Use on client stores: No
- **Growth** $79.0 (Lifetime Deal): Stores you can use it on: 5 stores; Use on client stores: Yes
- **Agency** $89.0 (Lifetime Deal): Stores you can use it on: Unlimited; Use on client stores: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `chatbots` -> capability pool `ai_chat_agents` (capability-pools.md section 21)
- Owned tools in that pool (capabilities.csv): Pickaxe [Med] License Tier 2 x1; NeuroBlock [High] Code-based x3 -> 3 Codes

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/webhook/make but the entry-tier list does not confirm it (unverified)
- Real limits: **3** - 1/2 entry-tier items are No/0. Key: Stores you can use it on: 1 store; Use on client stores: No
- Vendor health: **2** - 0 reviews; founded 2011-03
- Price/budget fit: **4** - Entry $25 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Does the chatbot make up prices or stock?** No. Prices, stock, shipping, tax and order status are read from WooCommerce when the reply is shown. If the data isn't there, the assistant says so and offers a person instead.
- **Which AI models does it use?** OpenAI, Anthropic Claude or Google Gemini, with your own API key. You pay the provider directly; there are no per-chat fees from us.
- **Do I need to code?** No. Install, paste your key, sync products and switch it on. Most stores are live in an afternoon.
- **Can I brand the chat?** Yes: name, logo, colors and font with a live preview, and no Powered by line.
- **What are the requirements?** WordPress 6.3 or higher, WooCommerce, and PHP 8.1 or higher.
- **What if it isn't a fit?** Buy with confidence: AppSumo purchases are covered by AppSumo's 60-day refund window. Try it on your store and ask for a refund if it isn't a fit.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 2 | |
| Real limits | 10 | 3 | |
| Vendor health | 10 | 2 | |
| Passive fit | 15 |  | |
| Bots that would use it | 5 |  | |
| Side-hustle angle | 5 |  | |
| Price/budget fit | 10 | 4 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py ninhle-ai-sales-assistant` then `python3 qa_scan.py ninhle-ai-sales-assistant`._
