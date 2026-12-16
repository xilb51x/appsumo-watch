# SecureGraph  
https://appsumo.com/products/securegraph/

**Why in this batch:** RADAR (labs); price $79.0 -> $49.0; Plus price $71.1 -> $44.1; tiers [['Solo / Startup', 79.0], ['Growth', 169.0], ['Agency', 599.0], ['Enterprise', 999.0]] -> [['Solo / Startup', 49.0], ['Growth', 129.0], ['Agency', 499.0], ['Enterprise', 699.0]]  
**Fetched:** 2026-12-16T06:31:34-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Solo / Startup at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: None days; max stack: 4
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-10-01; dates {'start_date': '2026-12-15T05:02:47.274735-06:00', 'end_date': None, 'schema_end_date': '2027-12-16T05:31:34.088553-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Solo / Startup** $49.0 (Lifetime Deal): Client organizations: 1; Analyst seats: 3; One-time AI credits: 5,000; Automated test runs/month: 4; Endpoint monitors: 10; Concurrent dev projects: 30; On-demand assessments/mo: 5; PR reviews per month: 10; Threat-model refresh/mo: 1; Concurrent scans: 3; Maximum scan duration: 2 hours; Continuous PR review: No; Recurring auto pentest: On demand; Portfolio, RoE, Comp.: No
- **Growth** $129.0 (Lifetime Deal): Client organizations: 1; Analyst seats: 10; One-time AI credits: 10,000; Automated test runs/month: 12; Endpoint monitors: 25; Concurrent dev projects: 50; On-demand assessments/mo: 15; PR reviews per month: Unlimited; Threat-model refresh/mo: 10; Concurrent scans: 5; Maximum scan duration: 3 hours; Continuous PR review: Yes; Recurring auto pentest: Included; Portfolio, RoE, Comp.: No
- **Agency** $499.0 (Lifetime Deal): Client organizations: 5; Analyst seats: 15; One-time AI credits: 10,000; Automated test runs/month: 50; Endpoint monitors: 50; Concurrent dev projects: Per client org; On-demand assessments/mo: 15 per client; PR reviews per month: Unlimited; Threat-model refresh/mo: 10 per client; Concurrent scans: 5 per client; Maximum scan duration: 3 hours; Continuous PR review: Yes; Recurring auto pentest: Included; Portfolio, RoE, Comp.: Yes
- **Enterprise** $699.0 (Lifetime Deal): Client organizations: 15; Analyst seats: No seat limit; One-time AI credits: 10,000; Automated test runs/month: 120; Endpoint monitors: 150; Concurrent dev projects: Unlimited; On-demand assessments/mo: Unlimited; PR reviews per month: Unlimited; Threat-model refresh/mo: Unlimited; Concurrent scans: 10; Maximum scan duration: 3 hours; Continuous PR review: Yes; Recurring auto pentest: Included; Portfolio, RoE, Comp.: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `vpn-privacy` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/mcp but the entry-tier list does not confirm it (unverified)
- Real limits: **2** - 3/17 entry-tier items are No/0. Key: Client organizations: 1; Analyst seats: 3; One-time AI credits: 5,000; Automated test runs/month: 4
- Vendor health: **0** - 0 reviews; founded 2026-10
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Is this really lifetime access?** Yes. You pay once for access to the tier you buy, including improvements to the features in that tier. Add-on products released later are separate.
- **What happens when the AI credits run out?** The platform keeps working. Connect your own model key so your provider bills you directly, or buy a top-up in the workspace.
- **Do I need my own AI key?** No. The included credits are enough to start and evaluate. A key is the cheapest way to keep heavy usage going afterwards.
- **Can I use it for my clients?** Yes on the MSSP and Enterprise / White-label tiers, which include client organizations, signed authorization, a portfolio console and per-client reporting. Solo / Startup and Growth are single-organization licences.
- **Where does my data live?** In your organization's own security store, with raw evidence retained for 90 days by default and findings and reports kept for the life of the account.
- **Can it be automated in CI?** Yes. A CI endpoint starts a diff-scoped test from a deployment, and an MCP server connects editors and agents such as Cursor, Claude Code and Copilot.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 2 | |
| Real limits | 10 | 2 | |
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

_Next: read full Q&A with `python3 qa_fetch.py securegraph` then `python3 qa_scan.py securegraph`._
