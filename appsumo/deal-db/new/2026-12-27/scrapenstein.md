# Scrapenstein  
https://appsumo.com/products/scrapenstein/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-27T06:31:57-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Spark at $79.0 (Plus price on listing: $71.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 4
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 2; buyers 4
- Vendor founded: 2026-09-08; dates {'start_date': '2026-12-26T13:50:35.327433-06:00', 'end_date': None, 'schema_end_date': '2027-12-27T05:31:56.817963-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Spark** $79.0 (Lifetime Deal): Calls at 2 credits: 5,000; Credits a month: 10,000; Open sites: All your credits; Guarded sites: 4 GB a month; AI requests: $2 of AI a month; Requests a minute: 120; Team seats: 3; Watched pages: 25; Scheduled calls: 50
- **Bolt** $149.0 (Lifetime Deal): Calls at 2 credits: 25,000; Credits a month: 50,000; Open sites: All your credits; Guarded sites: 10 GB a month; AI requests: $5 of AI a month; Requests a minute: 400; Team seats: 10; Watched pages: 150; Scheduled calls: 50
- **Surge** $299.0 (Lifetime Deal): Calls at 2 credits: 100,000; Credits a month: 200,000; Open sites: All your credits; Guarded sites: 26 GB a month; AI requests: $10 of AI a month; Requests a minute: 1,200; Team seats: 30; Watched pages: 1,000; Scheduled calls: 50
- **Storm** $499.0 (Lifetime Deal): Calls at 2 credits: 250,000; Credits a month: 500,000; Open sites: All your credits; Guarded sites: 65 GB a month; AI requests: $20 of AI a month; Requests a minute: 2,400; Team seats: 60; Watched pages: 2,000; Scheduled calls: 50

### Pre-fill: overlap and gap
- AppSumo subcategory `web-scraping` -> capability pool `scraping_data` (capability-pools.md section 8)
- Owned tools in that pool (capabilities.csv): BrowserAct [High] License Tier 1 x1; Notte [High] License Tier 1 x1; ZeroWork [Med (High once hosted)] License Tier 3 x1

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/mcp but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/9 entry-tier items are No/0. Key: Calls at 2 credits: 5,000; Credits a month: 10,000; Open sites: All your credits; Guarded sites: 4 GB a month
- Vendor health: **0** - 0 reviews; founded 2026-09
- Price/budget fit: **2** - Entry $79 vs ~$100 November discretionary (no business tool budget); refund 60 days
- Unanswered top questions: 2

### FAQ (first 6)
- **Is this really lifetime access?** Yes. You pay once and keep your tier's credits, monthly AI, limits and features, including updates to them.
- **What does one credit buy?** One page, with proxies, bandwidth and Chrome included. Ready-made endpoints have their own prices, shown before you run them. A summary or a set of named fields costs 1 credit for the page, and the AI comes out of your tier's monthly AI.
- **What happens when I run out of credits?** Calls stop until your monthly credits start again, and you are never charged extra. You can also move to a higher tier through AppSumo.
- **How much AI is included?** Every month you get $2 of AI on Spark, $5 on Bolt, $10 on Surge and $20 on Storm. A typical page of about 8,000 tokens costs less than half a cent, so $2 is about 490 pages turned into named fields or a summary. Longer pages use more. AI costs $0.30 for a million tokens read and $1.20 for a million 
- **What happens when my AI credit runs out?** You choose. Add your own OpenRouter, Vercel AI Gateway or Ollama key in Settings and carry on, paying your provider directly. Or buy a top-up from us in Billing, from $10, which doesn't expire. If you do neither, AI requests are refused free of charge until your AI starts again the next month. Readi
- **What is Guarded traffic, and which sites use it?** Open sites let our datacenter proxies in, so only your credits limit how much you read. Guarded sites need a residential proxy, and your tier has an amount of that traffic each month. When it is used up, Open sites go on working and Guarded calls fail free until the next month. Every endpoint is lis

### Top Q&A
- 2026-12-27 **Can you include the ad library** Hi which ad libraries are included? Are they all.in Rival ads too?
  - (no founder reply)
- 2026-12-27 **Company website crawl** Hi Chris, congrats on the launch! Two quick questions before grabbing a plan: 1. Does the endpoint automatically grab emails and socials from the company’s website in the same call, or does that take a second scrape? 2. Brand assets: Can we extract s
  - (no founder reply)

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
| Price/budget fit | 10 | 2 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py scrapenstein` then `python3 qa_scan.py scrapenstein`._
