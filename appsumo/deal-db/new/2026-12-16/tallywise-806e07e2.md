# Tallywise  
https://appsumo.com/products/tallywise-806e07e2/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-16T15:24:09-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Lifetime access at $39.0 (Plus price on listing: $35.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 1
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-12-01; dates {'start_date': '2026-12-16T07:27:56.771123-06:00', 'end_date': None, 'schema_end_date': '2027-12-16T14:24:08.172072-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Lifetime access** $39.0 (Lifetime Deal): UK and US books: Yes; CSV import + audit trail: Yes; Accountant tax pack: Yes; Pay once, no subscription: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `accounting` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions make but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/4 entry-tier items are No/0. Key: UK and US books: Yes; CSV import + audit trail: Yes; Accountant tax pack: Yes; Pay once, no subscription: Yes
- Vendor health: **0** - 0 reviews; founded 2026-12
- Price/budget fit: **3** - Entry $39 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **How do I connect my bank to Tallywise?** You upload a CSV export from your bank or card statement. Live bank connections are coming soon but not available yet.
- **Will re-uploading the same statement duplicate transactions?** No, re-uploading the same statement will not double-count transactions.
- **Does Tallywise file my tax return?** No. Tallywise prepares tax-ready records; it does not submit a tax return to HMRC or the IRS. Your accountant files from the pack it produces.
- **What's included in the tax pack?** A profit and loss statement, category-to-tax-line mapping, a reconciliation your accountant can check, and a one-click CSV export, shaped for UK Self Assessment / Corporation Tax or US Schedule C.
- **Is this a subscription?** No. It's a one-time payment of $79 USD per business. Nothing renews and nothing expires.
- **Can I try it before creating an account?** Yes, you can try it free with your own bank statement with no signup. The file is processed in memory and not stored.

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
| Price/budget fit | 10 | 3 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py tallywise-806e07e2` then `python3 qa_scan.py tallywise-806e07e2`._
