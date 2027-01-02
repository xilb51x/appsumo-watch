# NAS Ledger  
https://appsumo.com/products/nas-ledger/

**Why in this batch:** RADAR (labs); rating None -> 5; tiers [['Essential', 48.0], ['Growth', 180.0]] -> [['Essential', 48.0], ['Growth', 180.0], ['Group', 890.0]]  
**Fetched:** 2027-01-02T06:31:44-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Essential at $48.0 (Plus price on listing: $43.2)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: 5.00 from 1 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 1}; questions 2; buyers 3
- Vendor founded: 2026-07-15; dates {'start_date': '2026-11-19T13:58:25.738214-06:00', 'end_date': None, 'schema_end_date': '2028-01-02T05:31:43.712709-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Essential** $48.0 (Lifetime Deal): Employee records: No; Salary slips: No; Payroll posting: No; Attendance records: No; Payroll cashflow planning: No; Sales & purchase orders: No; Forex revaluation runs: No; Consolidation: No; Eliminations & goodwill: No; Priority support: No
- **Growth** $180.0 (Lifetime Deal): Employee records: Yes; Salary slips: Yes; Payroll posting: Yes; Attendance records: Yes; Payroll cashflow planning: Yes; Sales & purchase orders: No; Forex revaluation runs: No; Consolidation: No; Eliminations & goodwill: No; Priority support: No
- **Group** $890.0 (Lifetime Deal): Employee records: Yes; Salary slips: Yes; Payroll posting: Yes; Attendance records: Yes; Payroll cashflow planning: Yes; Sales & purchase orders: Yes; Forex revaluation runs: Yes; Consolidation: Yes; Eliminations & goodwill: Yes; Priority support: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `accounting` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api but the entry-tier list does not confirm it (unverified)
- Real limits: **1** - 10/10 entry-tier items are No/0. Key: Employee records: No; Salary slips: No; Payroll posting: No; Attendance records: No
- Vendor health: **0** - 1 reviews, 5.00 avg; founded 2026-07
- Price/budget fit: **3** - Entry $48 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Is NAS Ledger a true double-entry accounting system, or just an invoicing tool?** NAS Ledger is a complete, audit-ready double-entry accounting engine. Every invoice, vendor bill, expense, and bank transaction generates balanced debit and credit entries mapped to your Chart of Accounts. You get real-time Trial Balance, Balance Sheet, Profit & Loss, and Cash Flow statements.
- **Which currencies does NAS Ledger support, and how does multi-currency work?** You can set your organization's functional currency to any global currency (USD, EUR, GBP, AED, SAR, etc.) and issue invoices, record expenses, or run bank accounts in foreign currencies. Real-time exchange rates are automatically fetched, and the Growth tier includes automated foreign exchange (For
- **Can I import historical transactions and bank statements?** Yes. You can import opening balances, customers, vendors, and chart of accounts via CSV. For banking, you can upload bank statements directly using standard formats (CSV, OFX, QFX, QIF) with an intuitive column-mapping and staging review before anything touches your ledger.
- **Can I invite my external accountant or bookkeeper?** Yes. Team seats can be assigned specific role-based permissions (Owner, Admin, Accountant, Viewer). Inviting your accountant does not require extra software for them—they simply log in to your workspace with their credentials.
- **Can I stack codes or upgrade to a higher tier later?** Yes, you can upgrade between tiers (from Tier 1 to Tier 2 or Tier 3, or from Tier 2 to Tier 3) within your AppSumo account by paying the difference within your 60-day refund window, or by redeeming additional codes following AppSumo’s standard license upgrade rules.
- **Does the AI assistant post transactions directly to my ledger without my knowledge?** Never. NAS Ledger follows a strict human-in-the-loop architecture. When the AI extracts data from an uploaded receipt, vendor bill, or bank document, it generates a balanced Draft Voucher. These drafts sit in your Approvals queue for you or your admin to review, edit, and approve before any entry is

### Top Q&A
- 2026-11-28 **Can NAS Ledger keep BRL books while consolidating in USD?** I like that the consolidation is built into the same workspace as the books. A Brazilian subsidiary may keep its books in reais while its parent reports in dollars. Can the same consolidation use closing rates for balance-sheet items and period-avera
  - founder: Yes—NAS Ledger supports this exact setup. Your Brazilian subsidiary keeps its books in BRL, and the group is consolidated and presented in USD. Each company keeps its own functional currency; the group presentation currency is chosen separately on the consolidation. For a subsidiary in a different currency, NAS Ledger applies different rates to dif
- 2026-12-16 **How do you compare to the Sphere deal?** 
  - founder: Both tools tackle bookkeeping and invoicing, but they are built for different types of businesses and operational needs: 1. International & Multi-Currency vs. US Solopreneur Focus: - Sphere is tailored primarily for US-based solo business owners and freelancers who want straightforward invoicing with low-fee ACH payment collection (via Stripe/Plaid

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 2 | |
| Real limits | 10 | 1 | |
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

_Next: read full Q&A with `python3 qa_fetch.py nas-ledger` then `python3 qa_scan.py nas-ledger`._
