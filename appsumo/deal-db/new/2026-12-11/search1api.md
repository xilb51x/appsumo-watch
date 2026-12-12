# Search1API  
https://appsumo.com/products/search1api/

**Why in this batch:** RADAR (labs); price $49.0 -> $59.0; Plus price $44.1 -> $53.1; tiers [['1 Code', 49.0], ['2 Codes', 98.0], ['3 Codes', 147.0], ['4 Codes', 196.0]] -> [['1 Code', 59.0], ['2 Codes', 118.0]]  
**Fetched:** 2026-12-11T23:25:19-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $59.0 (Plus price on listing: $53.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 2
- Rating: 5.00 from 2 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 2}; questions 9; buyers 66
- Vendor founded: 2024-10-11; dates {'start_date': '2026-09-08T11:36:01.765350-05:00', 'end_date': None, 'schema_end_date': '2027-12-11T22:00:37.065618-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $59.0 (Lifetime Deal): One-time API credits: 80,000
- **2 Codes** $118.0 (Lifetime Deal): One-time API credits: 160,000

### Pre-fill: overlap and gap
- AppSumo subcategory `apis-integrations` -> capability pool `automation_glue` (capability-pools.md section 20)
- Owned tools in that pool (capabilities.csv): Activepieces [Med] License Tier 3 x1; ZeroWork [Med (High once hosted)] License Tier 3 x1; Twidget.io [Med] Business Plan (Code-based x3 -> 3 Codes)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **5** - Entry tier lists: One-time API credits: 80,000
- Real limits: **2** - 0/1 entry-tier items are No/0. Key: One-time API credits: 80,000
- Vendor health: **1** - 2 reviews, 5.00 avg; founded 2024-10
- Price/budget fit: **3** - Entry $59 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **How quickly will I receive search results?** Search results are typically delivered within 1-2 seconds, giving your application near-instant responses.
- **Which search engines are supported?** The Search endpoint covers general web engines like Google, Bing, DuckDuckGo, Yahoo, and Yandex; developer and community sources like GitHub, arXiv, Reddit, and X; media and reference like YouTube, Wikipedia, Grokipedia, and IMDb; and the Chinese web, including WeChat, Bilibili, Baidu, Bing China, Y
- **Why does some website crawling fail?** Not every site can be crawled every time, but Search1API has dedicated parsers for LinkedIn, Reddit, X, YouTube, GitHub, Hacker News, Stack Overflow, WeChat, Bilibili, and more that return clean Markdown. Login-walled or blocked pages return a named error instead of a blank page, and failed crawls a
- **How can I use this product?** Call the REST API with an API key, connect the hosted MCP server with OAuth or an API key in Claude, Cursor, Windsurf, and other MCP clients, or use the s1 CLI, agent skills, and the official TypeScript and Python SDKs. There's also a verified n8n node, Vercel AI SDK tools, and plugins for OpenClaw,
- **Do you store the search results?** No, Search1API doesn't store search results. Each request is processed in real time and results are returned immediately.
- **How are credits counted?** Most calls cost 1 credit: a search, news query, crawl, sitemap, or trending request. Crawl highlights add 2 credits only when passages come back, screenshots cost 2, Maps costs 3 per page of up to 20 places, and Agentic Search costs 5. Deep search costs 1 credit plus 1 per successfully crawled page.

### Top Q&A
- 2026-12-01 **loving your tool so far! question** wondering if you have any plans to add twitter as a source to find trending topics or see what people say for a certain keyword or topic?
  - founder: Founder here, thanks Wonka! Good timing: X is now in our trending feed, so you can pull what's trending on X alongside GitHub and Hacker News. For a keyword or topic, set search_service to X to see what people are posting (1 credit per search), or use the Social Media API for public X posts and replies as JSON. Docs: s1.dev/docs
- 2026-11-05 **How is this Different from WebClaw?** 
  - founder: Hi, founder here! There's overlap: both products offer web search and crawling. Webclaw's public listing emphasizes turning pages into Markdown or structured JSON. Search1API's focus is multi-source web access for AI agents: you can choose sources such as Google, Bing, Reddit, GitHub, YouTube, and WeChat, then retrieve page content when needed. We 
- 2026-10-09 **Where is Search1API data processed, and how do you ensure GDPR compliance and protect customer data?** I'm considering Search1API for professional AI research and client workflows in Norway/EU. Before purchasing, could you clarify: 1. Where are your API servers hosted? Is any data processed or transferred to mainland China? 2. Can China-based employee
  - founder: Founder here. Our core API servers are hosted in Germany. We have not completed GDPR certification. We do not provide a signed DPA, a published subprocessor list, or an EU-only residency guarantee, and we do not hold SOC 2, ISO 27001, or an independent security audit report. https://s1.dev/privacy describes what the service may process, including a
- 2026-09-18 **Appsumo users** Appsumo users dont like one time credits. Try adding some monthly recurring credits if you wakt sales to start coming in. Even if 90% wont login again on your platform. This is what we crave
  - founder: Founder here — thanks for the honest and direct feedback, Johnny! On our platform at s1.dev, we already offer monthly recurring credit tiers, so the model and infrastructure are already fully supported. We hear you loud and clear on what the AppSumo community prefers, and we will definitely consider bringing a monthly recurring credit structure to 
- 2026-11-03 **Average success rate** What is the average success rate of proxies when pinging a website?
  - founder: Hi Paul, thanks for asking. We don't publish a single average success rate, because it depends heavily on the target site and how strictly it blocks automated traffic. Two things worth knowing for this deal: 1. This AppSumo deal is for API credits (search, crawl, and the other API endpoints), not our proxy plans. Static ISP and Rotating Residential

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 5 | |
| Real limits | 10 | 2 | |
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

_Next: read full Q&A with `python3 qa_fetch.py search1api` then `python3 qa_scan.py search1api`._
