# Google Maps Scraper  
https://appsumo.com/products/google-maps-extractor-13d5443c/

**Why in this batch:** RADAR (labs); price $59.0 -> $19.0; Plus price $53.1 -> $17.1; tiers [['Starter', 59.0], ['Unlimited', 129.0]] -> [['Unlimited', 19.0]]  
**Fetched:** 2027-01-02T06:31:38-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Unlimited at $19.0 (Plus price on listing: $17.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 1
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 1
- Vendor founded: 2023-03-04; dates {'start_date': '2026-12-30T08:30:50.648757-06:00', 'end_date': None, 'schema_end_date': '2028-01-02T05:31:37.710369-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Unlimited** $19.0 (Lifetime Deal): Searches/month: Unlimited; Devices and team members: Unlimited; Average leads per search: ~500

### Pre-fill: overlap and gap
- AppSumo subcategory `web-scraping` -> capability pool `scraping_data` (capability-pools.md section 8)
- Owned tools in that pool (capabilities.csv): BrowserAct [High] License Tier 1 x1; Notte [High] License Tier 1 x1; ZeroWork [Med (High once hosted)] License Tier 3 x1
- **NO-GO hint:** text matches a ruled-out category (reviews/reputation, done-for-you, lead lists, SEO reports). Default Skip.

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/3 entry-tier items are No/0. Key: Searches/month: Unlimited; Devices and team members: Unlimited; Average leads per search: ~500
- Vendor health: **1** - 0 reviews; founded 2023-03
- Price/budget fit: **4** - Entry $19 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Is this really a one-time payment?** Yes. You pay once on AppSumo and keep your plan's monthly searches, with no subscription. The only optional extra is enrichment credits, if you ever need more than the free ones.
- **How is this different from Outscraper and Apify?** They charge for each result, so a bigger list costs more. Here a search counts as one search however many businesses it finds, about 500 on average. The app also runs on your own computer instead of in the cloud.
- **What data do I get for each business?** 50+ data points, including name, phone, website, address, category, rating, number of reviews and opening hours. You can also collect the customer reviews themselves.
- **Do I get email addresses?** Yes, through enrichment. It visits each business's website and collects emails, phones and social links. You get 100 free credits every month, which covers about 500 websites. More credits are optional and billed separately.
- **What do I need to run it?** A Windows, Mac or Linux computer. Download the app, choose what you want to find and where, then press Run. You don't need to write any code.
- **Can I connect it to my other tools?** Yes. Export your leads to CSV, Excel or JSON and import them anywhere. Developers can also use the built-in API from Python, Node.js or anything that can make a web request.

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
| Price/budget fit | 10 | 4 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py google-maps-extractor-13d5443c` then `python3 qa_scan.py google-maps-extractor-13d5443c`._
