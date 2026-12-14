# SheetSense  
https://appsumo.com/products/sheetsense/

**Why in this batch:** RADAR (labs); price $59.0 -> $79.0; Plus price $53.1 -> $71.1; tiers [['License Tier 1', 59.0], ['License Tier 2', 119.0], ['License Tier 3', 199.0]] -> [['License Tier 1', 79.0], ['License Tier 2', 149.0], ['License Tier 3', 249.0]]  
**Fetched:** 2026-12-14T06:31:42-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: License Tier 1 at $79.0 (Plus price on listing: $71.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-11-14; dates {'start_date': '2026-12-12T13:22:55.855262-06:00', 'end_date': None, 'schema_end_date': '2027-12-14T05:31:41.656685-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **License Tier 1** $79.0 (Lifetime Deal): AI actions a month: 50; Saved sheets: 500; Storage: 100 MB; Sheet data a month: 150 MB; Requests a month: 1,000; Published pages (views): 10 (200); After 3 years: Keep the app; buy credit packs for AI
- **License Tier 2** $149.0 (Lifetime Deal): AI actions a month: 120; Saved sheets: 500; Storage: 200 MB; Sheet data a month: 300 MB; Requests a month: 1,500; Published pages (views): 25 (500); After 3 years: Keep the app; buy credit packs for AI
- **License Tier 3** $249.0 (Lifetime Deal): AI actions a month: 210; Saved sheets: 500; Storage: 300 MB; Sheet data a month: 400 MB; Requests a month: 2,500; Published pages (views): 50 (800); After 3 years: Keep the app; buy credit packs for AI

### Pre-fill: overlap and gap
- AppSumo subcategory `accounting` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/7 entry-tier items are No/0. Key: AI actions a month: 50; Saved sheets: 500; Storage: 100 MB; Sheet data a month: 150 MB
- Vendor health: **0** - 0 reviews; founded 2026-11
- Price/budget fit: **2** - Entry $79 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What does lifetime mean for this deal?** You keep access to SheetSense and your tier's features for as long as SheetSense is offered, including updates to those features. Your monthly AI actions are guaranteed for 3 years from activation; after that you keep the app, your sheets and every non-AI feature, and can buy credit packs for AI act
- **What counts as an AI action?** One run of an AI tool: explaining or writing a formula, asking a question about your data, or cleaning, splitting or categorizing a column; most count as one, a very large question counts as more, and a column job counts one action per 500 rows. The month-end export check is worked out by code in yo
- **What happens when the month's AI actions run out?** AI actions pause until the 1st of the next month (UTC), or keep going on credit packs you buy on the Plan page (200 for US$13, 500 for $29, 1,000 for $55, one credit an action, one payment each); nothing is charged automatically. The export check and everything else keep working, and unused actions 
- **What files can I upload, and how big?** CSV, .xlsx and .xls files up to 15 MB; a saved sheet keeps up to 5,000 rows and 50 columns within your tier's storage (100, 200 or 300 MB), and SheetSense tells you exactly how much was kept. The export check adds up every row of the tab, including rows a saved sheet does not keep.
- **Are there other limits?** By tier: 1,000, 1,500 or 2,500 requests to our servers and 150, 300 or 400 MB of saved-sheet data opened, run or saved a month; 10, 25 or 50 published formula pages with 200, 500 or 800 views a month in all; and at most 200 AI actions a day. At a limit nothing is deleted or charged, monthly limits r
- **Does it work with Google Sheets?** Every formula comes back in Excel and Google Sheets syntax. To work on a Google Sheet in the workspace, download it as CSV or .xlsx and upload that file.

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

_Next: read full Q&A with `python3 qa_fetch.py sheetsense` then `python3 qa_scan.py sheetsense`._
