# Magic Scraper  
https://appsumo.com/products/magic-scraper/

**Why in this batch:** RADAR (labs); rating None -> 3  
**Fetched:** 2026-12-19T06:32:25-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $19.0 (Plus price on listing: $17.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 1
- Rating: 3.00 from 1 reviews; distribution {'1': 0, '2': 0, '3': 1, '4': 0, '5': 0}; questions 3; buyers 9
- Vendor founded: 2026-09-02; dates {'start_date': '2026-12-10T06:26:15.119920-06:00', 'end_date': None, 'schema_end_date': '2027-12-19T05:32:25.171357-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $19.0 (Lifetime Deal): Pages per crawl: Unlimited; Drill-down rows: Every row; List of pages: Every address; Scheduled runs: Yes; Google Sheets and webhook: Yes; Compare runs and files: Yes; Named setups: Yes; Browsers per licence: Unlimited

### Pre-fill: overlap and gap
- AppSumo subcategory `lead-capture-forms` -> capability pool `forms_surveys` (capability-pools.md section 13)
- Owned tools in that pool (capabilities.csv): MetaSurvey [Med] Code-based x3 -> Plan 2

### Auto-scores (0-5)
- API/webhook/MCP in tier: **3** - Entry tier lists: Google Sheets and webhook: Yes
- Real limits: **5** - 0/8 entry-tier items are No/0. Key: Pages per crawl: Unlimited; Drill-down rows: Every row; List of pages: Every address; Browsers per licence: Unlimited
- Vendor health: **0** - 1 reviews, 3.00 avg; founded 2026-09
- Price/budget fit: **4** - Entry $19 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Do I actually need Pro?** Only if you want the page behind every row. Crawling pagination is free however many pages, and a dead tab's run is offered back later for free too. Drill-down runs on the first three rows for free so you can test it before buying. Pro adds saved setups, scheduling, running over a whole list of page
- **Can it tell me which leads I don't have yet?** Yes, with Pro. Scrape the directory, open the Changes tab, and choose Compare with a file (your CRM export as CSV, Excel or JSON). Rows not in your file are marked new and can be exported alone. Matching uses a shared column like phone or website, however it's formatted. The file is read locally and
- **Can it run on a schedule while I'm not there?** While Chrome is open, yes: a saved setup can run at a time or interval, collecting data and saving a CSV in a background tab. While Chrome is closed, no, since an extension can't wake a browser. A missed run happens shortly after you next open Chrome. For scraping on a machine that's asleep, the don
- **Will it work on the site I have in mind?** Probably. It reads what your browser has already rendered, including pages you're signed into. It can't reach closed shadow roots or data only a private API returns, and it pauses for you to solve bot checks. Try the free version on your exact page before paying.
- **Am I allowed to scrape a site?** That's between you and the site. Check its terms, respect robots.txt where it applies, consider data-protection law if rows are about people, and use the Gentle speed setting rather than hammering a site.
- **What if I change computer?** Paste the same licence key. One licence covers every browser and machine you use, with no device count and nothing to deactivate.

### Top Q&A
- 2026-12-18 **ChatGPT & Dashboard Pages** Do you plan to add ChatGPT? Does it also work on SaaS Dashboard Pages (on Chrome Browser & Web Apps) ?
  - founder: Hi! Yes to both. ChatGPT: it works today with your ChatGPT subscription through Codex (the ChatGPT desktop app, CLI or IDE extension). Setup is on our site: https://magicscraper.app/ To be upfront, the MCP setup takes several steps right now. It does work, and we're still working on making it simpler. A new release has been submitted to Chrome and 
- 2026-12-10 **whats the difference with webclaw?** 
  - founder: Good question! I tried webclaw to give you a fair answer. webclaw is a developer tool: a command line, API and MCP server that turns web pages into Markdown or JSON for AI agents. To get rows and columns, you write CSS selectors for each field, and its hosted version is a monthly subscription. Magic Scraper is no-code and runs in your own browser: 
- 2026-12-10 **MCP?** Hi, Any MCP integration? Best, Marcus
  - founder: Hi Marcus, yes! MCP support just shipped in version 2.1.9. It's live in Firefox now, and Chrome and Edge are in review, so it should reach those in the next few days. It's included in this deal at no extra cost. It works with Claude, Cursor and VS Code, in your own browser, so your logins work and nothing goes through our servers. Setup takes about

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 3 | |
| Real limits | 10 | 5 | |
| Vendor health | 10 | 0 | |
| Passive fit | 15 |  | |
| Bots that would use it | 5 |  | |
| Side-hustle angle | 5 |  | |
| Price/budget fit | 10 | 4 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py magic-scraper` then `python3 qa_scan.py magic-scraper`._
