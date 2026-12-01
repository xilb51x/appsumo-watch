# Webclaw  
https://appsumo.com/products/webclaw/

**Why in this batch:** end date None -> 2026-12-29T05:59:59Z  
**Fetched:** 2026-12-01T14:25:46-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Tier 1 at $59.0 (Plus price on listing: $53.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 4
- Rating: 4.96 from 26 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 1, '5': 25}; questions 80; buyers 812
- Vendor founded: 2026-04-01; dates {'start_date': '2026-10-28T12:00:00-05:00', 'end_date': '2026-12-28T23:59:59-06:00', 'schema_end_date': None, 'timer_reason': None, 'timer_end_date': None}; ending soon: False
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
- Vendor health: **2** - 26 reviews, 4.96 avg; founded 2026-04
- Price/budget fit: **3** - Entry $59 vs ~$100 November discretionary (no business tool budget); refund 60 days
- Unanswered top questions: 3

> AppSumo review summary: Customers appreciate Webclaw, praising its straightforward pricing of one credit per page, which includes rendering, blocked pages, and AI extraction into custom schemas. Users benefit from the ability to deliver clean Markdown or structured JSON and seamless integration with AI agents. While some users noted minor issues like occasional extraction failures, the platform now clearly indicates when a page requires JavaScript, preventing unnecessary retries. Overall, Webclaw is a standout tool for web scraping, making it a solid buy for anyone looking to enhance their AI workflows. With a 60-day money-back guarantee, it's worth giving it a try!

### FAQ (first 6)
- **What is Webclaw?** Webclaw is a web extraction toolkit that turns any website into clean, structured data. Output formats include markdown, JSON, HTML, plain text, and an LLM-optimized mode that strips noise and cuts token count by around 90% compared with raw HTML.
- **How is Webclaw different from headless browser scrapers?** Webclaw uses HTTP with TLS fingerprint impersonation instead of spinning up a headless browser, so most pages return in well under 200ms with no Selenium or Playwright dependency. Content extraction runs through a readability-scoring pipeline, so a headless browser usually isn't needed.
- **Can I try Webclaw before buying?** Yes. The open-source core is free to self-host with no limits and no card required, so you can run the full engine yourself before deciding. This AppSumo deal is a one-time lifetime purchase for the managed cloud API, not a subscription.
- **Can I self-host Webclaw?** Yes. Webclaw is open source under AGPL-3.0, so you can run the CLI, REST API server, or MCP server on your own infrastructure, with Docker images and one-line deploy scripts available.
- **What output formats are supported?** Six formats: markdown, JSON, HTML, plain text, an LLM-optimized format, and raw HTML. The LLM format runs a multi-step pipeline that strips noise to cut token usage for AI consumption.
- **How many tools does the webclaw MCP server have?** Local MCP (npx -y @webclaw/mcp, v0.7.2): 14 tools. scrape, crawl, select, screenshot, map, batch, extract, summarize, diff, brand, research, search, list_extractors and vertical_scrape. Hosted MCP (https://api.webclaw.io/mcp, sign in with your API key): 11 tools. scrape, search, extract, map, batch,

### Top Q&A
- 2026-11-30 **US geographic routing** Hi Valerio, I purchased Webclaw Tier 3 and connected it to Rerun through your native MCP package. My Rerun server is hosted in Germany, and Webclaw consequently returns German-localized shopping results, including euro pricing and German delivery inf
  - (no founder reply)
- 2026-12-01 **How do you stay in business when you are offering an LTD? No one that has come here has been able to do this.** 
  - (no founder reply)
- 2026-11-28 **The documentation says "Maximum 20 watches per user"** Is it max of 20 watches for all tiers when we run Webclaw? Thank you.
  - (no founder reply)
- 2026-11-26 **WebClaw vs Self Hosted Crawl4AI - Questions** Used the WebClaw MCP on 240 small-business sites and compared it with self-hosted Crawl4AI. On the same 30 URLs, Crawl4AI matched or beat WebClaw on every field, because WebClaw's markdown strips headers and footers, where emails, phones and socials 
  - founder: Hi, Thanks for testing this on real sites. That's the most useful kind of feedback. - Footers: the MCP scrape tool reads main content only, which drops headers and footers. The REST API keeps them by default: /v1/scrape has only_main_content off unless you turn it on, plus include_selectors and exclude_selectors. I'm adding a keep-footer option to 
- 2026-11-26 **Text** Does it also extract TEXT only? Let's say a blog page and I want to extract content only , is it ok? I did not see this option on your panel!
  - founder: Hi, Yes. In the dashboard playground, pick the "Text" format, and turn on "Only main content" to drop menus and footers on a blog post. Over the API, send "formats": ["text"], or "llm" for a shorter version for AI tools. Best, Massi Webclaw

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
