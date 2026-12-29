# CleanedWeb  
https://appsumo.com/products/cleanedweb/

**Why in this batch:** RADAR (labs); rating None -> 5  
**Fetched:** 2026-12-29T06:32:09-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $59.0 (Plus price on listing: $53.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 5
- Rating: 5.00 from 2 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 2}; questions 0; buyers 6
- Vendor founded: 2026-01-26; dates {'start_date': '2026-12-25T04:15:55.536423-06:00', 'end_date': None, 'schema_end_date': '2027-12-29T05:31:39.963018-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $59.0 (Lifetime Deal): Record credits: 100,000; Seats and workspaces: Unlimited
- **2 Codes** $118.0 (Lifetime Deal): Record credits: 200,000; Seats and workspaces: Unlimited
- **3 Codes** $177.0 (Lifetime Deal): Record credits: 300,000; Seats and workspaces: Unlimited
- **4 Codes** $236.0 (Lifetime Deal): Record credits: 400,000; Seats and workspaces: Unlimited
- **5 Codes** $295.0 (Lifetime Deal): Record credits: 500,000; Seats and workspaces: Unlimited

### Pre-fill: overlap and gap
- AppSumo subcategory `web-scraping` -> capability pool `scraping_data` (capability-pools.md section 8)
- Owned tools in that pool (capabilities.csv): BrowserAct [High] License Tier 1 x1; Notte [High] License Tier 1 x1; ZeroWork [Med (High once hosted)] License Tier 3 x1

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/mcp/zapier/n8n but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/2 entry-tier items are No/0. Key: Record credits: 100,000; Seats and workspaces: Unlimited
- Vendor health: **0** - 2 reviews, 5.00 avg; founded 2026-01
- Price/budget fit: **3** - Entry $59 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What do I get with this deal?** One code gives you 100,000 record credits on CleanedWeb, and you can stack up to 5 codes for 500,000. One credit (shown as a Unit in the app) pays for one record an API returns, such as one product, job or listing. Credits never expire, and you can spend them on any catalog API or on APIs you build 
- **What counts as a record, and what if a run fails?** Each item an API returns is one record. A run that finds nothing, or fails before saving anything, costs nothing. If a run stops partway, you pay only for the records it already saved, and duplicates are never charged.
- **Which websites does it work with?** Public ones: online stores, job boards, real estate, reviews, social and more. The catalog has 1,000+ APIs ready to run. To build your own, paste the URL of a page anyone can open without logging in, and you see the records and fields it returns before you spend any credits.
- **What happens when a website changes?** Catalog APIs are checked every day. When one keeps failing, it is rebuilt from the site as it is now and swapped in only after it passes the same checks, with the same API ID and URL. If a rebuild has to drop or retype a field, it ships as a new major version, and the version you pinned keeps answer
- **How is this different from Apify, Firecrawl or Browse AI?** Most scraping tools give you a scraper or a page's content, and keeping the output correct when the site changes is up to you. CleanedWeb gives you a maintained REST API for each site: a fixed schema, versioned fields and repairs when the site changes. You pay only for the records it returns, not fo
- **What does it integrate with?** A REST API described by an OpenAPI spec; SDKs for Python, JavaScript/TypeScript and Go; an MCP server for Claude, ChatGPT, Cursor and other AI agents; Zapier, n8n, Dify and GitHub Actions; and tools for LangChain, LlamaIndex and the Vercel AI SDK.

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
| Price/budget fit | 10 | 3 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py cleanedweb` then `python3 qa_scan.py cleanedweb`._
