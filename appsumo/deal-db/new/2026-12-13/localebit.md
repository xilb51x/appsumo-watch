# LocaleBit  
https://appsumo.com/products/localebit/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-13T21:35:21-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Unlimited at $67.0 (Plus price on listing: $60.3)
- Refund window: 60 days; redeem within: 60 days; max stack: 1
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-05-01; dates {'start_date': '2026-12-13T06:32:14.382961-06:00', 'end_date': None, 'schema_end_date': '2027-12-13T20:35:21.444362-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Unlimited** $67.0 (Lifetime Deal): Domains: Install on unlimited domains; Updates: Free 1 year update, then renews at $25/yr.; AI Translation: Add your OpenAI compatible api for AI translations.; Dockerised: Setup and run quickly

### Pre-fill: overlap and gap
- AppSumo subcategory `dev-utilities` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **5** - Entry tier lists: AI Translation: Add your OpenAI compatible api for AI translations.
- Real limits: **5** - 0/4 entry-tier items are No/0. Key: Domains: Install on unlimited domains; Updates: Free 1 year update, then renews at $25/yr.; AI Translation: Add your OpenAI compatible api for AI translations.; Dockerised: Setup and run quickly
- Vendor health: **0** - 0 reviews; founded 2026-05
- Price/budget fit: **2** - Entry $67 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What is LocaleBit?** LocaleBit is a self-hosted, Docker-ready translation dashboard designed for developers and webmasters to easily manage and translate JSON localization files.
- **How does the AI translation work?** Connect your preferred OpenAI-compatible API key and endpoint (supporting OpenAI, DeepSeek, LM Studio, Ollama, and more), and LocaleBit can translate your JSON files into over 20 languages instantly. You control the model, custom endpoints, and the system prompt to match your brand voice.
- **Does it support nested JSON structures?** Yes, LocaleBit fully supports nested JSON. The parsing engine maintains the integrity of your original schema, letting you translate complex objects and deeply nested keys while keeping the output production-ready.
- **How is it installed?** LocaleBit is built for Docker deployment. Extract the package, configure your environment variables (translation path, admin password, port, session secret), and launch with docker compose up -d.
- **What are the license terms and update policy?** Every purchase includes a lifetime license with permanent access to your translation data and dashboard regardless of how many sites you manage. The first year of updates is free; an optional $25/year fee keeps you current after that.
- **Can I run this software without Docker?** Yes, you can run LocaleBit directly on your host with Node.js 22+ (Node.js 26 recommended), loading environment variables with node's env-file flag.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 5 | |
| Real limits | 10 | 5 | |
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

_Next: read full Q&A with `python3 qa_fetch.py localebit` then `python3 qa_scan.py localebit`._
