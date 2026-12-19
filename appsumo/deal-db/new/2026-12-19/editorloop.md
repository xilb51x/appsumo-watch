# EditorLoop  
https://appsumo.com/products/editorloop/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-19T06:32:09-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 site at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2023-05-15; dates {'start_date': '2026-12-18T11:47:09.962431-06:00', 'end_date': None, 'schema_end_date': '2027-12-19T05:32:08.612236-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 site** $49.0 (Lifetime Deal): Sites: 1; Updates: For life; AI fees: Paid to your own AI provider
- **3 sites** $149.0 (Lifetime Deal): Sites: 3; Updates: For life; AI fees: Paid to your own AI provider
- **10 sites** $299.0 (Lifetime Deal): Sites: 10; Updates: For life; AI fees: Paid to your own AI provider

### Pre-fill: overlap and gap
- AppSumo subcategory `ai-writing-copywriting` -> capability pool `ai_writing` (capability-pools.md section 1)
- Owned tools in that pool (capabilities.csv): First Book ai [High] License Tier 4 x1; Followr [High] Code-based x10 -> 10 Codes; NinjaTools [High] License Tier 2 x2; Vocable AI [High] License Tier 3 x1; EmailWritr [Med] Code-based x1 -> 1 Code; HelloScribe [Med] License Tier 2 x1; Video To Blog [Med] License Tier 2 x2; AISEO.ai [Low] Code-based x1; Bramework [Low] License Tier 1 x1; ConversAI [Low] License Tier 2 x1

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/mcp but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/3 entry-tier items are No/0. Key: Sites: 1; Updates: For life; AI fees: Paid to your own AI provider
- Vendor health: **1** - 0 reviews; founded 2023-05
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What is EditorLoop?** EditorLoop is a WordPress plugin by QuantoSei that works like a small AI newsroom on your own site. It finds stories and topics, reads several sources, writes an attributed article with your AI provider, checks it against those sources, adds credited images and SEO fields, and saves it as a draft fo
- **How is it different from other AI writing plugins?** EditorLoop starts from sources: it reads several articles on a topic, drops sources that don't match, and writes from that research. It then checks citations, originality and an optional fact check, and handles credited images, SEO fields, schema, internal links and a review inbox.
- **Does it copy the source articles?** It is built not to. The originality check measures how much of each source the new text repeats, using 8-word overlap and the longest copied run, with quotations ignored. Above your limit, the article waits in Review, is rewritten once, or is only flagged.
- **Can I review articles before they go live?** Yes, and that is the default: new articles are saved as drafts in a Review inbox with trust results and quality checks. You can publish, schedule or reject each one, with a one-hour undo.
- **Can EditorLoop run on full autopilot?** Yes. The newsroom can publish on its own or auto-approve only drafts that pass every check, within limits you set for articles per day, changes per day, email send windows and monthly budget. Every action is logged with one-click undo.
- **Which AI providers does it work with, and what does writing cost?** Anthropic Claude, OpenAI, Google Gemini, Cloudflare Workers AI or any OpenAI-compatible endpoint such as Groq, DeepSeek, OpenRouter or local Ollama. You use your own API key and the provider bills you directly; EditorLoop adds no per-article fee. On our own news site, 216 articles cost a median of $

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 2 | |
| Real limits | 10 | 5 | |
| Vendor health | 10 | 1 | |
| Passive fit | 15 |  | |
| Bots that would use it | 5 |  | |
| Side-hustle angle | 5 |  | |
| Price/budget fit | 10 | 3 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py editorloop` then `python3 qa_scan.py editorloop`._
