# CertiWatch  
https://appsumo.com/products/certiwatch/

**Why in this batch:** RADAR (labs); rating None -> 5  
**Fetched:** 2026-12-25T06:31:44-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Starter at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: 5.00 from 1 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 1}; questions 0; buyers 2
- Vendor founded: 2026-11-30; dates {'start_date': '2026-12-16T09:37:16.712705-06:00', 'end_date': None, 'schema_end_date': '2027-12-25T05:31:44.471796-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Starter** $49.0 (Lifetime Deal): Certificates: 25; Check frequency: Hourly; Alert channels: Slack, Teams and webhooks; API access: No
- **Agency** $99.0 (Lifetime Deal): Certificates: Up to 100; Check frequency: Hourly; Alert channels: Slack, Teams, webhooks, Jira, Servicenow; API access: Yes
- **MSP** $199.0 (Lifetime Deal): Certificates: 500; Check frequency: Hourly; Alert channels: Slack, Teams, webhooks, Jira, Servicenow; API access: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `vpn-privacy` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **3** - Entry tier lists: Alert channels: Slack, Teams and webhooks
- Real limits: **4** - 1/4 entry-tier items are No/0. Key: Certificates: 25; Check frequency: Hourly; Alert channels: Slack, Teams and webhooks; API access: No
- Vendor health: **0** - 1 reviews, 5.00 avg; founded 2026-11
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Do I need to install anything?** No agents or server access are required. Add a domain and monitoring starts immediately.
- **Does it work with Let's Encrypt auto-renewals?** Yes, CertiWatch verifies that auto-renewals actually deployed, not just that they were issued, which matters now that Let's Encrypt email reminders have ended.
- **Can my clients see their own status?** Yes, you can share read-only status pages and white-label reports with clients through client workspaces.
- **How does the 14-day money-back guarantee work?** All plans come with a 14-day money-back guarantee.
- **How is CertiWatch different from Chill SSL?** CertiWatch adds client workspaces, automatic subdomain discovery, Teams, Jira and ServiceNow alerts, and client PDF reports, at a lower cost per domain as you grow.
- **What data sources does CertiWatch use?** CertiWatch checks certificates using two independent data sources: live TLS scans and Certificate Transparency logs.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 3 | |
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

_Next: read full Q&A with `python3 qa_fetch.py certiwatch` then `python3 qa_scan.py certiwatch`._
