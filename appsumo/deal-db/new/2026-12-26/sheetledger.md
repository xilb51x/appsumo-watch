# SheetLedger  
https://appsumo.com/products/sheetledger/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-26T06:31:49-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 5
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2025-11-29; dates {'start_date': '2026-12-25T11:47:04.485047-06:00', 'end_date': None, 'schema_end_date': '2027-12-26T05:29:16.054057-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $49.0 (Lifetime Deal): Non-expiring page credits: 2,000 pages; Drive/Gmail access needed: None
- **2 Codes** $98.0 (Lifetime Deal): Non-expiring page credits: 4,000 pages; Drive/Gmail access needed: None
- **3 Codes** $147.0 (Lifetime Deal): Non-expiring page credits: 6,000 pages; Drive/Gmail access needed: None
- **4 Codes** $196.0 (Lifetime Deal): Non-expiring page credits: 8,000 pages; Drive/Gmail access needed: None
- **5 Codes** $245.0 (Lifetime Deal): Non-expiring page credits: 10,000 pages; Drive/Gmail access needed: None

### Pre-fill: overlap and gap
- AppSumo subcategory `accounting` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **0** - No API, webhook or MCP mentioned for this deal
- Real limits: **5** - 0/2 entry-tier items are No/0. Key: Non-expiring page credits: 2,000 pages; Drive/Gmail access needed: None
- Vendor health: **0** - 0 reviews; founded 2025-11
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **How do page credits work in SheetLedger?** One credit processes one PDF page of either a bank statement or a supplier invoice. Your 2,000 credits per code never expire and failed or blank pages are not charged.
- **Which banks and currencies are supported?** SheetLedger works with major US, UK, EU, Canadian, and Australian banks including Chase, Bank of America, Wells Fargo, Barclays, HSBC, Lloyds, Monzo, and Wise. It supports USD, GBP, EUR, CAD, AUD, SGD, INR, and CNY with native date and number formatting.
- **Does SheetLedger work with scanned PDFs?** Yes, SheetLedger supports both native digital PDFs and scanned PDF statements or invoices. Any potential OCR discrepancy is flagged automatically in amber so you can verify it immediately.
- **Do I need to connect my bank account or share passwords?** No, SheetLedger never uses Open Banking connections or bank credentials. It only reads the PDF files you drop into the Google Sheets sidebar.
- **Are my PDFs stored on your servers?** No, pages are processed ephemerally in memory and discarded immediately after extraction. The add-on only requests two minimal Google Sheets scopes with zero access to Google Drive or Gmail.
- **Can I stack multiple AppSumo codes?** Yes, you can stack up to 5 codes for up to 10,000 non-expiring page credits. Simply enter your next code in the Activate License box inside the sidebar whenever your current key finishes.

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
| Price/budget fit | 10 | 3 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py sheetledger` then `python3 qa_scan.py sheetledger`._
