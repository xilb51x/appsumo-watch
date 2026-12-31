# ggdocs  
https://appsumo.com/products/ggdocs/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-31T06:31:38-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Lifetime at $99.0 (Plus price on listing: $89.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 1
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-11-18; dates {'start_date': '2026-12-30T19:25:26.106029-06:00', 'end_date': None, 'schema_end_date': '2027-12-31T04:47:04.892378-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Lifetime** $99.0 (Lifetime Deal): Assistants: 3; Pages per assistant: 500; Answers per month: 2,000; Domains per assistant: 10

### Pre-fill: overlap and gap
- AppSumo subcategory `chatbots` -> capability pool `ai_chat_agents` (capability-pools.md section 21)
- Owned tools in that pool (capabilities.csv): Pickaxe [Med] License Tier 2 x1; NeuroBlock [High] Code-based x3 -> 3 Codes

### Auto-scores (0-5)
- API/webhook/MCP in tier: **0** - No API, webhook or MCP mentioned for this deal
- Real limits: **5** - 0/4 entry-tier items are No/0. Key: Assistants: 3; Pages per assistant: 500; Answers per month: 2,000; Domains per assistant: 10
- Vendor health: **0** - 0 reviews; founded 2026-11
- Price/budget fit: **2** - Entry $99 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What do I get with the lifetime deal?** Three assistants that read up to 500 pages each, and up to 2,000 answers a month across them. You also get the gap list, question log and weekly docs refresh.
- **What happens when my docs don't have the answer?** The assistant says it isn't sure and points the user to your support team. The question then appears in your gap list.
- **Do I need my own OpenAI key?** No, answers are included in your monthly limit.
- **Which docs sites does it work with?** Any public docs site whose text is in the page's HTML and that lets you add a script tag. It can't read pages behind a login, PDFs, or pages that only appear after JavaScript runs.
- **What happens if I reach my monthly limit?** The assistant tells visitors to check the docs or contact support until your limit resets at the start of the next month.
- **How does it stay up to date when I change my docs?** ggdocs re-reads your docs every week, and you can press Refresh docs at any time.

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
| Price/budget fit | 10 | 2 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py ggdocs` then `python3 qa_scan.py ggdocs`._
