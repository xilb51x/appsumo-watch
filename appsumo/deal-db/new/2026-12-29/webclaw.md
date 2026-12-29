# Webclaw  
https://appsumo.com/products/webclaw/

**Why in this batch:** end date 2026-12-29T05:59:59Z -> 2027-01-01T05:59:59Z  
**Fetched:** 2026-12-29T06:32:34-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Tier 1 at $59.0 (Plus price on listing: $53.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 4
- Rating: 4.91 from 44 reviews; distribution {'1': 0, '2': 0, '3': 1, '4': 2, '5': 41}; questions 126; buyers 1321
- Vendor founded: 2026-04-01; dates {'start_date': '2026-12-29T00:00:00-06:00', 'end_date': '2026-12-31T23:59:59-06:00', 'schema_end_date': None, 'timer_reason': {'reason': 'Plus access ending', 'messaging': {'extra_large': 'Plus access ends in', 'large': 'Plus access ends in', 'medium': 'Plus access ends in', 'small': 'Plus access ends in', 'info_tip': "Plus members, this is your last chance to grab this exclusive deal before it's gone!"}, 'sale_ends_at': None}, 'timer_end_date': None}; ending soon: True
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
- Vendor health: **2** - 44 reviews, 4.91 avg; founded 2026-04
- Price/budget fit: **3** - Entry $59 vs ~$100 November discretionary (no business tool budget); refund 60 days
- Unanswered top questions: 3

> AppSumo review summary: Webclaw offers AI-ready page content, including Markdown, summaries, and custom structured fields, with JavaScript rendering and blocked-page handling included for one credit per page. Its hosted MCP server connects to clients such as Claude, ChatGPT, Cursor, and VS Code with one URL; self-hosted MCP rendering requires an API key. The service also supports search, research, crawling, mapping, and monitoring. The available information does not establish customer-review trends, a $59 price, a 60-day money-back guarantee, or claims about the most-upvoted reviews.

### FAQ (first 6)
- **What is Webclaw?** Webclaw turns web pages into clean data for AI agents and apps. Send a link and get Markdown, plain text, JSON, a summary, brand details or the fields you ask for. On our 77 public test pages, the LLM format used 91% fewer tokens than the original HTML.
- **How is Webclaw different from headless browser scrapers?** Webclaw reads most pages without opening a browser, so they come back quickly: the median was 0.4 seconds per page on our 77 public test pages. When a page needs JavaScript, Webclaw opens it in a browser for you. It's still one credit, and you have no browser to run or maintain.
- **Can I try Webclaw before buying?** Yes. The open-source core is free to self-host with no limits and no card required, so you can run the full engine yourself before deciding. This AppSumo deal is a one-time lifetime purchase for the managed cloud API, not a subscription.
- **Can I self-host Webclaw?** Yes. Webclaw is open source under AGPL-3.0, so you can run the CLI, REST API server, or MCP server on your own infrastructure, with Docker images and one-line deploy scripts available.
- **What output formats are supported?** Markdown, plain text, an LLM format with the menus and clutter removed, JSON and raw HTML. In the same call you can also ask for the page's links, a summary, brand details, a diff against an earlier version, or your own fields by sending a schema.
- **How many tools does the webclaw MCP server have?** The hosted server (https://api.webclaw.io/mcp, sign in with your Webclaw account) has 9 tools: scrape, search, map, crawl, crawl_status, research, research_status, saved_logins and report_url. Scrape also covers batch, extract, summarize and brand, so your agent spends less context on tool descripti

### Top Q&A
- 2026-12-29 **Can´t Buy ?!** Hi, I can´t buy a plan, why?
  - (no founder reply)
- 2026-12-28 **Question on the new webclaw update 1.0** Hi WebClaw team, Thank you for continuing to improve WebClaw. I just retested the ChatGPT MCP integration, and two issues remain unresolved: 1. Batch scraping: The MCP interface still limits requests to 10 URLs instead of the announced 100 URLs per r
  - (no founder reply)
- 2026-12-16 **Product Updates? Youtube Scrapping?** It seems like the youtube portion of the product is not working. I tried it several ways and getting errors. Is this something you have to constantly resolve due to youtube changing limitations. { "error": "YouTube video data is unavailable. Captions
  - founder: Damariusz3 and user380, I’m sorry this has been failing. I checked both request IDs. Both returned 502 errors, and neither used any credits. I need to correct my earlier update. I saw successful response codes, but when I checked the actual content, the transcripts were missing. Yesterday I fixed a problem on Webclaw’s side that caused immediate fa
- 2026-12-28 **How to crawl 1,500 pages with a 1,000-credit limit efficiently?** I want to crawl a website with around 1,500 web pages. Here is the limit of 1,000. How to crawl this to make sure of the optimum use of credits? I think during the free trial, there was no limitation like 1,000. Why so?
  - (no founder reply)
- 2026-12-24 **Tier Comparison: Commercial Usage Rights, Workspaces, API Keys & Undisclosed Plan Limits** Hi Valerio, The AppSumo pricing table clearly outlines the credit, research and concurrency limits. However, could you please clarify how the four lifetime tiers differ regarding the following? 1. Commercial usage rights, including agency use and int
  - founder: Hi! In tier order, 1 / 2 / 3 / 4: 1. Agency work and customer-facing products are allowed on all four. Reselling raw API access isn't. 2. No tier has separate workspaces. Use one API key per client or project. 3. API keys: as many as you need, on all tiers. 4. All keys share one credit balance. You can see usage per key, but you can't set a credit 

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
