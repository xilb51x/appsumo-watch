# ApexEAA Studio  
https://appsumo.com/products/apexeaa-studio/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-12T06:31:21-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Tier 1 Starter at $39.0 (Plus price on listing: $35.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-12-01; dates {'start_date': '2026-12-11T22:53:56.316300-06:00', 'end_date': None, 'schema_end_date': '2027-12-12T05:31:21.402539-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Tier 1 Starter** $39.0 (Lifetime Deal): Client domains: 10; Pages per audit: 25; White-label PDF: No; Weekly monitoring: No; Webhook alerts: No
- **Tier 2 Pro Agency** $79.0 (Lifetime Deal): Client domains: 35; Pages per audit: 50; White-label PDF: Yes; Weekly monitoring: Yes; Webhook alerts: Yes
- **Tier 3 Enterprise Agency** $149.0 (Lifetime Deal): Client domains: 100; Pages per audit: 100; White-label PDF: Yes; Weekly monitoring: Yes; Webhook alerts: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `cookie-consent` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **1** - Entry tier says: Webhook alerts: No
- Real limits: **3** - 3/5 entry-tier items are No/0. Key: Client domains: 10; Pages per audit: 25; White-label PDF: No; Weekly monitoring: No
- Vendor health: **0** - 0 reviews; founded 2026-12
- Price/budget fit: **3** - Entry $39 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Does ApexEAA Studio use a JavaScript accessibility overlay widget?** No. EU regulators explicitly state that JavaScript overlays do not achieve Directive (EU) 2019/882 compliance. ApexEAA Studio crawls real HTML, CSS, and ARIA and gives developers exact copy-paste source-code patches.
- **Which compliance standards and EU languages are supported?** Every crawl checks 19 deterministic rules mapped to EN 301 549 v4.1.1 and WCAG 2.2 Level AA, outputs a VPAT readiness table, and generates Annex V EU Accessibility Statements in English, German, French, Spanish, and Dutch.
- **Can agencies white-label client reports and PDFs?** Yes. Tier 2 and Tier 3 include full White-Label Branding with your agency name, accent color, shareable live client links, and executive PDF exports with zero ApexEAA Studio branding.
- **How do weekly monitors and webhook alerts work?** On Tier 2 and Tier 3, ApexEAA Studio automatically re-scans monitored client domains every Monday at 07:00 UTC and sends instant Slack, Discord, or n8n webhook alerts whenever a score drops below your threshold.
- **Can I upgrade tiers later without losing saved audits or statements?** A: Yes. Upgrading your license inside AppSumo updates your domain limits, pages-per-audit quota, and white-label features automatically while preserving all audit history, saved statements, and monitors.
- **Do I need to install a plugin or script on client websites?** No. ApexEAA Studio audits live public HTML pages remotely from the URL—zero WordPress plugins, zero third-party scripts, and zero page-speed impact on client sites.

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
| Price/budget fit | 10 | 3 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py apexeaa-studio` then `python3 qa_scan.py apexeaa-studio`._
