# LedgerLocal  
https://appsumo.com/products/ledgerlocal/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-16T00:09:04-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Pro Lifetime at $9.0 (Plus price on listing: $8.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 2
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-12-15; dates {'start_date': '2026-12-15T11:17:46.590913-06:00', 'end_date': None, 'schema_end_date': '2027-12-15T23:09:03.618643-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Pro Lifetime** $9.0 (Lifetime Deal): Multi-sheet Excel (.xlsx): Yes; QuickBooks 3/4-col & .QBO: Yes; Xero & Clean CSV exports: No; 12-month batch PDF merge: No; 100% browser-local: No; Transferable devices: 3 devices
- **Firm Lifetime** $29.0 (Lifetime Deal): Multi-sheet Excel (.xlsx): No; QuickBooks 3/4-col & .QBO: No; Xero & Clean CSV exports: Yes; 12-month batch PDF merge: Yes; 100% browser-local: Yes; Transferable devices: 10 devices

### Pre-fill: overlap and gap
- AppSumo subcategory `accounting` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **0** - No API, webhook or MCP mentioned for this deal
- Real limits: **3** - 3/6 entry-tier items are No/0. Key: Xero & Clean CSV exports: No; 12-month batch PDF merge: No; 100% browser-local: No; Transferable devices: 3 devices
- Vendor health: **0** - 0 reviews; founded 2026-12
- Price/budget fit: **4** - Entry $9 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Does LedgerLocal upload my bank statement to a server?** No. PDFs are parsed entirely in your browser memory using PDF.js. Zero statements or amounts are uploaded to any server.
- **What file types does LedgerLocal support?** It works with digital, text-based bank or credit card statement PDFs (US, UK, EU). Scanned image PDFs without a text layer are not supported; you'll need to download the digital version from your bank portal.
- **What's included in the free tier?** You can convert 1 PDF at a time, up to 2 pages or 50 rows, to CSV for free, letting you test your exact bank layout before buying.
- **What does the Pro license unlock?** Pro ($9.99 once) unlocks unlimited pages and transactions per PDF, 12-month batch merge with dedupe review, multi-sheet Excel with live SUMIF and Schedule C tabs, QuickBooks/Xero/.OFX exports, PII redaction, and 3 transferable browser activations.
- **How is the Firm license different from Pro?** Firm ($39.99 once) includes everything in Pro plus up to 10 transferable browser activations across team seats, making it suited for CPAs and bookkeeping firms serving multiple clients.
- **Does LedgerLocal check my statement for errors?** Yes. It checks Opening + Credits minus Debits against the Ending Balance and verifies row-by-row running balances, flagging discrepancies before you export.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 0 | |
| Real limits | 10 | 3 | |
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

_Next: read full Q&A with `python3 qa_fetch.py ledgerlocal` then `python3 qa_scan.py ledgerlocal`._
