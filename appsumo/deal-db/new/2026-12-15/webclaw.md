# Webclaw  
https://appsumo.com/products/webclaw/

**Why in this batch:** now ENDING SOON  
**Fetched:** 2026-12-15T03:51:10-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Tier 1 at $59.0 (Plus price on listing: $53.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 4
- Rating: 4.93 from 29 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 2, '5': 27}; questions 97; buyers 961
- Vendor founded: 2026-04-01; dates {'start_date': '2026-10-28T12:00:00-05:00', 'end_date': '2026-12-28T23:59:59-06:00', 'schema_end_date': None, 'timer_reason': {'reason': 'General access ending', 'messaging': {'extra_large': 'Deal ends in', 'large': 'Deal ends in', 'medium': 'Deal ends in', 'small': 'Deal ends in', 'info_tip': "This deal is only in our store for a limited time. Don't miss out!"}, 'sale_ends_at': None}, 'timer_end_date': None}; ending soon: True
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Tier 1** $59.0 (Lifetime Deal): Credits per month: 5,000; One-time credits: 25,000; Research runs per month: 8; Max sources: 10; Concurrency: 10
- **Tier 2** $149.0 (Lifetime Deal): Credits per month: 9,000; One-time credits: 150,000; Research runs per month: 15; Max sources: 20; Concurrency: 25
- **Tier 3** $259.0 (Lifetime Deal): Credits per month: 40,000; One-time credits: 300,000; Research runs per month: 30; Max sources: 30; Concurrency: 50
- **Tier 4** $399.0 (Lifetime Deal): Credits per month: 125,000; One-time credits: 600,000; Research runs per month: 60; Max sources: 100; Concurrency: 100

### Pre-fill: overlap and gap
- AppSumo subcategory `web-scraping` -> capability pool `scraping_data` (capability-pools.md section 8)
- Owned tools in that pool (capabilities.csv): BrowserAct [High] License Tier 1 x1; Notte [High] License Tier 1 x1; ZeroWork [Med (High once hosted)] License Tier 3 x1
- Previously scored theme: rpa_scrape (Scrape/crawl/extract API + 12-14 tool MCP; BrowserAct T1 (20k credits), Notte T1 and Bright Data/Exa connectors already cover it; AGPL core is free to self-host)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/mcp but the entry-tier list does not confirm it (unverified)
- Real limits: **2** - 0/5 entry-tier items are No/0. Key: Credits per month: 5,000; One-time credits: 25,000; Research runs per month: 8; Max sources: 10
- Vendor health: **2** - 29 reviews, 4.93 avg; founded 2026-04
- Price/budget fit: **3** - Entry $59 vs ~$100 November discretionary (no business tool budget); refund 60 days
- Unanswered top questions: 1

> AppSumo review summary: Webclaw is built to return pages in text agents can read, with rendering, blocked-page handling and AI extraction included at one credit per page. Its hosted MCP server connects to Claude, ChatGPT, Cursor and VS Code with one URL; the open-source server can also render JavaScript pages when configured with an API key. The available information does not verify customer-review claims, ratings, pricing offers or guarantees.

### FAQ (first 6)
- **What is Webclaw?** Webclaw is a web extraction toolkit that turns any website into clean, structured data. Output formats include markdown, JSON, HTML, plain text, and an LLM-optimized mode that strips noise and cuts token count by around 90% compared with raw HTML.
- **How is Webclaw different from headless browser scrapers?** Webclaw uses HTTP with TLS fingerprint impersonation instead of spinning up a headless browser, so most pages return in well under 200ms with no Selenium or Playwright dependency. Content extraction runs through a readability-scoring pipeline, so a headless browser usually isn't needed.
- **Can I try Webclaw before buying?** Yes. The open-source core is free to self-host with no limits and no card required, so you can run the full engine yourself before deciding. This AppSumo deal is a one-time lifetime purchase for the managed cloud API, not a subscription.
- **Can I self-host Webclaw?** Yes. Webclaw is open source under AGPL-3.0, so you can run the CLI, REST API server, or MCP server on your own infrastructure, with Docker images and one-line deploy scripts available.
- **What output formats are supported?** Six formats: markdown, JSON, HTML, plain text, an LLM-optimized format, and raw HTML. The LLM format runs a multi-step pipeline that strips noise to cut token usage for AI consumption.
- **How many tools does the webclaw MCP server have?** Local MCP (npx -y @webclaw/mcp, v0.7.2): 14 tools. scrape, crawl, select, screenshot, map, batch, extract, summarize, diff, brand, research, search, list_extractors and vertical_scrape. Hosted MCP (https://api.webclaw.io/mcp, sign in with your API key): 11 tools. scrape, search, extract, map, batch,

### Top Q&A
- 2026-12-15 **credit usage** Is there an example of what someone can do with 5,000 credits vs 9,000 credits? I understand nobody can account for every possible scenario. I'm just trying to decide which package makes sense if I decide to purchase this.
  - (no founder reply)
- 2026-12-14 **Lifetime Tier Limits, Roadmap & Hybrid Deployment** Hi Valerio! I've been reviewing your documentation, GitHub repository, changelog, and roadmap. I'm particularly interested in combining self-hosted Webclaw with your cloud API. 1. Will upcoming roadmap features be included in their corresponding life
  - founder: Hi! You can run the open-source engine locally and send selected URLs to the cloud. Local processing doesn’t spend Webclaw credits. 1. Use the inclusions listed for your lifetime tier when deciding. I can’t promise every future feature at no extra charge. 2. All four tiers currently allow 20 page watches. Higher limits on larger plans are on the ro
- 2026-12-11 **Few queries on Limits and extraction points** Hi , just a few questions before I purchase: 1. Can Webclaw discover LinkedIn posts, jobs, Reddit discussions and X posts using keywords to identify buying signals and trending topics, without providing specific URLs? 2. Can it extract Instagram prof
  - founder: Hi! For buying signals, I’d use Webclaw to find candidate links and check them before treating them as leads. 1. You can search by keyword without URLs. Use /v1/search with include_domains to narrow results to Reddit, LinkedIn or X. Coverage depends on public indexing. It won’t give you a live social feed or consistently retrieve every post. 2. The
- 2026-12-01 **Pro (AppSumo Tier 3) — protected retail product pages we can't get through** Hi support team, I've encountered some issues with the Pro and have documented in details in the email to the admin address, with subject line: Pro (AppSumo Tier 3) — protected retail product pages we can't get through. Please take a look and appreci
  - founder: Hi Quincy, we got your email, thanks for the detailed list. We're testing those stores now and will reply by email. Massi, founder
- 2026-12-03 **Pre-sale questions pt.1** Hi Valerio, A few questions: 1. Can the hosted MCP server connected to ChatGPT retrieve up to 500 Reddit comments per thread, or does that require the local MCP server or REST API? 2. Does a successful Reddit extraction containing 500 comments still 
  - founder: Hi Alex, 1. Yes, from the hosted MCP in ChatGPT. The scrape tool returns the Reddit thread as text, and we ask Reddit for up to 500 comments per thread. Comments come as a flat list, without the reply nesting. If you want structured JSON per comment (author, score, etc.), that is the REST endpoint /v1/scrape/reddit or the local MCP. 2. Yes, one pag

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 2 | |
| Real limits | 10 | 2 | |
| Vendor health | 10 | 2 | |
| Passive fit | 15 |  | |
| Bots that would use it | 5 |  | |
| Side-hustle angle | 5 |  | |
| Price/budget fit | 10 | 3 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py webclaw` then `python3 qa_scan.py webclaw`._
