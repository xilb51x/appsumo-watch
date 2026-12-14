# List & Table Scraper  
https://appsumo.com/products/list-table-scraper/

**Why in this batch:** RADAR (labs); rating None -> 5  
**Fetched:** 2026-12-14T06:31:38-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $19.0 (Plus price on listing: $17.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 1
- Rating: 5.00 from 1 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 1}; questions 1; buyers 11
- Vendor founded: 2025-08-26; dates {'start_date': '2026-11-19T09:49:13.078079-06:00', 'end_date': None, 'schema_end_date': '2027-12-14T05:31:37.969782-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $19.0 (Lifetime Deal): Find, preview, edit cols: Yes; Pages per run: Up to 500; Saved recipe per website: Yes; Lifetime Pro license: 1 browser; Future Pro updates: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `web-scraping` -> capability pool `scraping_data` (capability-pools.md section 8)
- Owned tools in that pool (capabilities.csv): BrowserAct [High] License Tier 1 x1; Notte [High] License Tier 1 x1; ZeroWork [Med (High once hosted)] License Tier 3 x1

### Auto-scores (0-5)
- API/webhook/MCP in tier: **0** - No API, webhook or MCP mentioned for this deal
- Real limits: **5** - 0/5 entry-tier items are No/0. Key: Pages per run: Up to 500; Lifetime Pro license: 1 browser
- Vendor health: **0** - 1 reviews, 5.00 avg; founded 2025-08
- Price/budget fit: **4** - Entry $19 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Is List & Table Scraper free?** Yes, it's free to install and use. Free reads up to 3 pages or scroll rounds per run. An optional Pro license (from USD 4 a month) reads up to 500 pages per run and saves a recipe per website.
- **What can it export to?** You can download results as CSV, Excel (.xlsx) or JSON, or copy everything as tab-separated text to paste into Google Sheets or Excel.
- **Does it work on multi-page lists?** Yes. Point it at the site's Next button and use Crawl pages to collect page after page until there's no Next link or the page limit is reached, with a short wait between pages.
- **Can it handle infinite scroll pages?** Yes, the add-on scrolls down and keeps adding rows until no new ones appear or the page/scroll limit is reached.
- **Is my data sent anywhere?** No. The add-on has no server; scraped data stays in your browser until you download or copy it. Only Pro license checks send a key, install ID, browser and OS name to Freemius, the payment provider.
- **What kinds of pages does it work with?** It's used for search results and product grids, job boards, directory listings, forum threads, app store listings, and Wikipedia or other HTML tables.

### Top Q&A
- 2026-11-28 **Can exports preserve Brazilian currency strings such as R$ 1.234,56?** Copying a web table straight into a spreadsheet saves a lot of cleanup. On Brazilian price lists, a dot can separate thousands and a comma marks decimals. Can exports preserve the original cells as text so the spreadsheet doesn't misread those prices
  - founder: Yes. In the Excel export, a column of prices like "R$ 1.234,56" is saved as text, exactly as it appears on the page, so Excel will not move the dot or the comma. If even one cell in a column has the R$ sign, the whole column stays text. If the prices have no currency sign, such as "1.234,56", List & Table reads the comma as the decimal mark and sav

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
| Price/budget fit | 10 | 4 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py list-table-scraper` then `python3 qa_scan.py list-table-scraper`._
