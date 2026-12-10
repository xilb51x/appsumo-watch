# Kladsafe  
https://appsumo.com/products/kladsafe/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-10T12:11:23-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Solo at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 2
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-11-22; dates {'start_date': '2026-12-09T22:08:15.134730-06:00', 'end_date': None, 'schema_end_date': '2027-12-10T11:11:23.172126-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Solo** $49.0 (Lifetime Deal): Active apps: 1; Verified checks / month: 2; GitHub Actions audits: No
- **Agency** $119.0 (Lifetime Deal): Active apps: 5; Verified checks / month: 10; GitHub Actions audits: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `dev-utilities` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/webhook/make but the entry-tier list does not confirm it (unverified)
- Real limits: **4** - 1/3 entry-tier items are No/0. Key: Active apps: 1; Verified checks / month: 2; GitHub Actions audits: No
- Vendor health: **0** - 0 reviews; founded 2026-11
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Can I check any website?** Use Kladsafe only on apps you own or have permission to assess. Deeper checks require domain verification and an eligible plan.
- **What does a Surface Check cover?** It reviews selected public signals such as security headers and discoverable policy pages. The report shows what was checked and what requires verification.
- **Will Kladsafe get my app approved for payments?** Kladsafe flags visible gaps such as missing policy and support pages. The payment provider makes its own approval decision.
- **Can I share the results with a client?** You can print a report to PDF. Review private findings before sharing it.
- **How are Agency repository checks handled?** The GitHub Actions audit runs in your own runner. Kladsafe receives masked findings and relevant metadata.
- **What counts toward the monthly allowance?** A verified check or verified recheck uses one check. Agency shares its allowance across active apps.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 2 | |
| Real limits | 10 | 4 | |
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

_Next: read full Q&A with `python3 qa_fetch.py kladsafe` then `python3 qa_scan.py kladsafe`._
