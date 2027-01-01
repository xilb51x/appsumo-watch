# InvoicePulse Pro  
https://appsumo.com/products/invoicepulse-pro/

**Why in this batch:** RADAR (labs); price $29.0 -> $18.0; Plus price $26.1 -> $16.2; tiers [['1 Code', 29.0], ['2 Codes', 58.0]] -> [['1 Code', 18.0], ['2 Codes', 36.0]]  
**Fetched:** 2027-01-01T06:31:58-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $18.0 (Plus price on listing: $16.2)
- Refund window: 60 days; redeem within: 60 days; max stack: 2
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-12-01; dates {'start_date': '2026-12-30T05:14:38.611617-06:00', 'end_date': None, 'schema_end_date': '2028-01-01T05:31:57.648245-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $18.0 (Lifetime Deal): Team seats: 1; Comm. white-label rights: No; Executive PDF themes: All 3; Saved client ledger: Unlimited; Overdue chaser emails: 3-stage kit
- **2 Codes** $36.0 (Lifetime Deal): Team seats: 5; Comm. white-label rights: Yes; Executive PDF themes: All 3; Saved client ledger: Unlimited; Overdue chaser emails: 3-stage kit

### Pre-fill: overlap and gap
- AppSumo subcategory `accounting` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions make but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 1/5 entry-tier items are No/0. Key: Team seats: 1; Comm. white-label rights: No; Executive PDF themes: All 3; Saved client ledger: Unlimited
- Vendor health: **0** - 0 reviews; founded 2026-12
- Price/budget fit: **4** - Entry $18 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Does InvoicePulse Pro require a subscription?** No. You pay once and keep Pro for life. There are no monthly fees.
- **Is my invoice data stored in the cloud?** No. Your invoices and client list stay in your own browser and do not sync between devices, so export a backup before clearing browser data. Our server only keeps your email, license details and basic usage counts.
- **What's included in the free plan?** Unlimited standalone A4 PDF invoices, 7 global currencies with automatic VAT/Tax, the Swiss Classic template, and local privacy, but it includes a small InvoicePulse footer.
- **What do I get with Pro Lifetime?** No InvoicePulse footer, your own logo and signature, all 3 themes, unlimited saved invoices, 3 reminder email templates, CSV export for your accountant, and use on up to 3 devices.
- **What do I get if I buy 2 codes?** Buy 2 codes and redeem both at invoicepulse.app/redeem with the same email. You get everything in Pro plus 5 team seats and commercial rights to use it for multiple client brands.
- **Can I generate a scannable payment QR code?** Yes. Paste your own payment link (Stripe, Wise, PayPal or similar) and the invoice shows a QR code your client can scan. Payments go straight to you; we do not process them.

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
| Price/budget fit | 10 | 4 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py invoicepulse-pro` then `python3 qa_scan.py invoicepulse-pro`._
