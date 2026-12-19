# Bill Llama  
https://appsumo.com/products/bill-llama/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-19T06:31:59-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $48.0 (Plus price on listing: $43.2)
- Refund window: 60 days; redeem within: 60 days; max stack: 1
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-02-21; dates {'start_date': '2026-12-18T23:49:00.093882-06:00', 'end_date': None, 'schema_end_date': '2027-12-19T05:31:59.038559-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $48.0 (Lifetime Deal): Monthly documents: 150; Users: Unlimited; Connected mailboxes/apps: Up to 5; Invoice & receipt reading: Yes; Bank reconciliation: Yes; Accounting sync: Yes; Cloud storage: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `accounting` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **0** - No API, webhook or MCP mentioned for this deal
- Real limits: **5** - 0/7 entry-tier items are No/0. Key: Monthly documents: 150; Users: Unlimited; Connected mailboxes/apps: Up to 5
- Vendor health: **0** - 0 reviews; founded 2026-02
- Price/budget fit: **3** - Entry $48 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What does Bill Llama do?** Bill Llama connects to your mailbox or accepts uploads, then reads bills, receipts, contracts and insurance documents, sorts them into categories, and sends invoices and receipts to your accounting software.
- **How often does my inbox get scanned?** Connected mailboxes are scanned once a day for new invoices and receipts.
- **Can I find older invoices?** Yes, you can bring in older invoices from a start date you choose using historical email scanning.
- **Which email providers can I connect?** Bill Llama connects to Outlook, Gmail, and any IMAP mailbox with an app password.
- **Can I export to Xero, QuickBooks or cloud storage?** Yes, reviewed bills sync to Xero, QuickBooks, FreeAgent, Sage and Zoho Books, and original files can be saved to Google Drive or OneDrive.
- **What access does connecting email give Bill Llama?** Bill Llama reads connected mailboxes to find bills and receipts, including attachments, and files are encrypted before storage.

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

_Next: read full Q&A with `python3 qa_fetch.py bill-llama` then `python3 qa_scan.py bill-llama`._
