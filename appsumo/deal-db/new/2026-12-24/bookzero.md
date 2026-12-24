# BookZero  
https://appsumo.com/products/bookzero/

**Why in this batch:** end date 2026-12-24T05:59:59Z -> 2026-12-28T05:59:59Z  
**Fetched:** 2026-12-24T06:31:47-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Tier 1 (Solo) at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 26; buyers 43
- Vendor founded: 2025-10-10; dates {'start_date': '2026-12-24T00:00:00-06:00', 'end_date': '2026-12-27T23:59:59-06:00', 'schema_end_date': None, 'timer_reason': {'reason': 'Plus access ending', 'messaging': {'extra_large': 'Plus access ends in', 'large': 'Plus access ends in', 'medium': 'Plus access ends in', 'small': 'Plus access ends in', 'info_tip': "Plus members, this is your last chance to grab this exclusive deal before it's gone!"}, 'sale_ends_at': None}, 'timer_end_date': None}; ending soon: True
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Tier 1 (Solo)** $49.0 (Lifetime Deal): Scans per month: 125; Google Drive import, QuickBooks export & Xero export: No; AI financial analyzer: No
- **Tier 2 (Growth)** $129.0 (Lifetime Deal): Scans per month: 400; Google Drive import, QuickBooks export & Xero export: Yes; AI financial analyzer: No
- **Tier 3 (Team)** $289.0 (Lifetime Deal): Scans per month: 1000; Google Drive import, QuickBooks export & Xero export: Yes; AI financial analyzer: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `accounting` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions make but the entry-tier list does not confirm it (unverified)
- Real limits: **2** - 2/3 entry-tier items are No/0. Key: Scans per month: 125; Google Drive import, QuickBooks export & Xero export: No; AI financial analyzer: No
- Vendor health: **0** - 0 reviews; founded 2025-10
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days
- Unanswered top questions: 4

### FAQ (first 6)
- **How do I get started with BookZero?** Sign up for a free account to get 50 credits. Upload your first receipt or bank statement from the dashboard to see AI-powered extraction in action.
- **What file formats are supported?** BookZero supports JPG, PNG, PDF, HEIC, and CSV file formats.
- **How does the AI extract receipt data?** BookZero's engine is built on a leading OCR model and fine-tuned on millions of receipt-specific data points, pulling vendor, date, tax, and total off a receipt in under 5 seconds.
- **How is BookZero different from QuickBooks or Xero?** BookZero focuses specifically on scanning and matching receipts and bank statements with AI, then syncing that clean, categorized data into QuickBooks or Xero as expenses, rather than being a full accounting suite.
- **Can I export my data?** Yes, you can export clean CSV files as well as CRA and IRS tax-ready reports (T2125/Schedule C).
- **How do I connect QuickBooks or Xero?** Matched receipts push directly to your books (or your accountant's) as expenses with the receipt file attached, no copy-paste required.

### Top Q&A
- 2026-12-15 **Does this work with WaveApps?** 
  - (no founder reply)
- 2026-12-08 **Plaid importing?** Besides manually scanning receipts, does BookZero support automatic import of bank transactions via Plaid? Thanks!
  - (no founder reply)
- 2026-11-24 **Is this specific to the US and Canada, or will it work in Europe** Is this specific to the US and Canada, and will it work in Europe. I imagine it can be customised to Euroland currency. Thanks
  - (no founder reply)
- 2026-11-16 **Whitelabling** I do bookkeeping already for various founders, trustees, and family offices. Will White-labeling be an option soon? Or be able to add more workspaces?
  - (no founder reply)
- 2026-11-08 **Could I also get the date and time notation in the UK style, using the day/month/year format?** 
  - founder: Hi A1+, Thanks for the suggestion. BookZero doesn't support UK day/month/year dates yet, but we're looking into adding that format. I'll update this thread when we have news.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 2 | |
| Real limits | 10 | 2 | |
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

_Next: read full Q&A with `python3 qa_fetch.py bookzero` then `python3 qa_scan.py bookzero`._
