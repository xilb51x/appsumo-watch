# Aurevouch  
https://appsumo.com/products/aurevouch/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-23T06:31:43-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $69.0 (Plus price on listing: $62.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-09-26; dates {'start_date': '2026-12-22T19:12:05.538495-06:00', 'end_date': None, 'schema_end_date': '2027-12-23T05:00:46.820593-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $69.0 (Lifetime Deal): Legal entities: 2; Rows per audit upload: 2,500; Read-only advisor seats: 3; VIES certificates/mo: 250; PDF/A-3b e-invoices/mo: 500; EN 16931 XML API: No
- **2 Codes** $138.0 (Lifetime Deal): Legal entities: 8; Rows per audit upload: 10,000; Read-only advisor seats: 8; VIES certificates/mo: 2,000; PDF/A-3b e-invoices/mo: 5,000; EN 16931 XML API: Yes
- **3 Codes** $207.0 (Lifetime Deal): Legal entities: 25; Rows per audit upload: 25,000; Read-only advisor seats: 25; VIES certificates/mo: 25,000; PDF/A-3b e-invoices/mo: 25,000; EN 16931 XML API: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `accounting` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **1** - Entry tier says: EN 16931 XML API: No
- Real limits: **4** - 1/6 entry-tier items are No/0. Key: Legal entities: 2; Rows per audit upload: 2,500; Read-only advisor seats: 3; VIES certificates/mo: 250
- Vendor health: **0** - 0 reviews; founded 2026-09
- Price/budget fit: **2** - Entry $69 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Do I have to pay separately for PayoutGuard, RebateFlow, CashGate, and DriftClaim?** No. Every paid Aurevouch Suite tier (Starter $29/mo, Growth Pro $79/mo, and CFO Enterprise $199/mo) unlocks all four audit workbenches together under one billing plan.
- **Do I need platform OAuth permissions to start auditing?** No. Upload your existing .xlsx, .csv, or .tsv export directly or edit rows inline. Teams ready to automate can push weekly files to the authenticated REST Ingest API.
- **Are exported QuickBooks and Xero journal entries balanced?** Yes. Every voucher generated across all four audit engines enforces strict double-entry balance (SUM(Debit) = SUM(Credit)) with ASC 705-20 / IAS 2 rebate amortization.
- **How does EuroVAT work for single Shopify stores?** Single Shopify stores install EuroVAT natively from the Shopify App Store via Shopify Managed Pricing with a 30-day free trial. Multi-store and non-Shopify teams manage everything in Aurevouch.
- **Does EuroVAT work on Shopify Basic without Shopify Plus?** Yes. EuroVAT supports customer tax exemption on all Shopify plans plus guest B2B Draft Order tax-exempt checkout without requiring Shopify Plus.
- **What proof does EuroVAT store for EU tax audits?** Every validation records the normalized VAT number, company name, address returned by EU VIES, timestamp, and official VIES consultation ID, plus quarterly EU OSS and EC Sales List (ESL) CSV exports.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 1 | |
| Real limits | 10 | 4 | |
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

_Next: read full Q&A with `python3 qa_fetch.py aurevouch` then `python3 qa_scan.py aurevouch`._
