# ApexEAA Studio  
https://appsumo.com/products/apexeaa-studio/

**Why in this batch:** RADAR (labs); price $39.0 -> $19.0; Plus price $35.1 -> $17.1; tiers [['Tier 1 Starter', 39.0], ['Tier 2 Pro Agency', 79.0], ['Tier 3 Enterprise Agency', 149.0]] -> [['Tier 1 Starter', 19.0], ['Tier 2 Pro Agency', 49.0], ['Tier 3 Enterprise Agency', 99.0]]  
**Fetched:** 2026-12-20T06:31:40-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Tier 1 Starter at $19.0 (Plus price on listing: $17.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 1; buyers 0
- Vendor founded: 2026-12-01; dates {'start_date': '2026-12-11T22:53:56.316300-06:00', 'end_date': None, 'schema_end_date': '2027-12-20T05:31:39.939501-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Tier 1 Starter** $19.0 (Lifetime Deal): Client domains: 10; Pages per audit: 25; White-label PDF reports: No; Weekly monitoring: No; Webhook alerts: No
- **Tier 2 Pro Agency** $49.0 (Lifetime Deal): Client domains: 35; Pages per audit: 50; White-label PDF reports: Yes; Weekly monitoring: Yes; Webhook alerts: Yes
- **Tier 3 Enterprise Agency** $99.0 (Lifetime Deal): Client domains: 100; Pages per audit: 100; White-label PDF reports: Yes; Weekly monitoring: Yes; Webhook alerts: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `cookie-consent` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **1** - Entry tier says: Webhook alerts: No
- Real limits: **3** - 3/5 entry-tier items are No/0. Key: Client domains: 10; Pages per audit: 25; White-label PDF reports: No; Weekly monitoring: No
- Vendor health: **0** - 0 reviews; founded 2026-12
- Price/budget fit: **4** - Entry $19 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What should I try first?** Start with one public page you manage. Open a finding and review the evidence and suggested fix before assigning it to a developer.
- **What does an automated scan cover?** The scanner checks selected WCAG 2.2 criteria on the pages it reaches. Add manual testing, including keyboard and screen-reader checks, for a fuller evaluation.
- **How many client domains and pages can I scan?** Starter includes 10 domains and 25 pages per audit, Pro Agency includes 35 and 50, and Enterprise Agency includes 100 and 100. See the pricing table for the complete deal.
- **How do I share findings with a client?** Open a client report link or export the available results. Your AppSumo tier lists the report, branding, and monitoring features it includes.
- **Can I use the scanner without installing a plugin?** Enter a public URL to run the scan remotely. Developers can review the suggestions and apply changes in the site’s own code.
- **Which languages are available for statement drafts?** The builder offers English, German, French, Spanish, and Dutch. Review each draft against the service and the available evidence before publishing.

### Top Q&A
- 2026-12-14 **Number of domains** Hi, is it possible to delete domains and replace them with a new domain? Thanks
  - founder: Hi mrt, Yes—you can remove any domain from your Weekly Monitors at any time using the one-click Remove button to free up the slot and replace it with a new client domain. Your tier domain limit applies to active monitored domains, not lifetime domains, so agencies can rotate client sites freely as projects wrap up. On-demand audits can also be run 

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 1 | |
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

_Next: read full Q&A with `python3 qa_fetch.py apexeaa-studio` then `python3 qa_scan.py apexeaa-studio`._
