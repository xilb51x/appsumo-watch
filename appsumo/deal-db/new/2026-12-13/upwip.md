# Upwip  
https://appsumo.com/products/upwip/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-13T06:31:27-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Tier 1 at $79.0 (Plus price on listing: $71.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-01-01; dates {'start_date': '2026-12-13T03:54:43.268076-06:00', 'end_date': None, 'schema_end_date': '2027-12-13T05:31:27.195433-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Tier 1** $79.0 (Lifetime Deal): Workspaces: 1; Live Chat widget: No; Status Page: No; Surveys: No; API & Webhooks: No; MCP Server: No; Priority support: No
- **Tier 2** $299.0 (Lifetime Deal): Workspaces: 5; Live Chat widget: Yes; Status Page: Yes; Surveys: Yes; API & Webhooks: No; MCP Server: No; Priority support: No
- **Tier 3** $699.0 (Lifetime Deal): Workspaces: 10; Live Chat widget: Yes; Status Page: Yes; Surveys: Yes; API & Webhooks: Yes; MCP Server: Yes; Priority support: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `feedback-reviews` -> capability pool `forms_surveys` (capability-pools.md section 13)
- Owned tools in that pool (capabilities.csv): MetaSurvey [Med] Code-based x3 -> Plan 2

### Auto-scores (0-5)
- API/webhook/MCP in tier: **1** - Entry tier says: API & Webhooks: No; MCP Server: No
- Real limits: **2** - 6/7 entry-tier items are No/0. Key: Workspaces: 1; Live Chat widget: No; Status Page: No; Surveys: No
- Vendor health: **0** - 0 reviews; founded 2026-01
- Price/budget fit: **2** - Entry $79 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What is included in the Upwip suite?** Eight tools in one platform: Feedback Board, Public Roadmap, Changelog, Docs, Product Blog, Live Chat, Status Page, and Testimonial Page.
- **How does the automated feedback loop work?** Promote any chat message or upvote to your Roadmap in one click. Mark it Completed and Upwip drafts the Changelog and emails every voter.
- **Do I have to use every module?** No, every module can be toggled on or off in your dashboard, so you only enable what fits your stack.
- **How does the Live Chat widget work?** Drop in one 18KB script tag. Users can chat live, search docs, read changelogs, and submit feedback without leaving your app.
- **Can I use my own custom domain?** Yes. Host your full portal on your own domain with automatic SSL, custom logos, and brand colors.
- **Do you charge per tracked user or team member?** Never. Every plan includes unlimited seats, unlimited tracked users, and unlimited posts at a flat rate.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 1 | |
| Real limits | 10 | 2 | |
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

_Next: read full Q&A with `python3 qa_fetch.py upwip` then `python3 qa_scan.py upwip`._
