# ReviseBerry  
https://appsumo.com/products/reviseberry/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-03T08:40:11-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $39.0 (Plus price on listing: $35.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-10-07; dates {'start_date': '2026-12-03T07:13:41.457034-06:00', 'end_date': None, 'schema_end_date': '2027-12-03T07:29:38.338390-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $39.0 (Lifetime Deal): Active projects: 5; Team members: 2; Client reviewers: Unlimited; Workspaces: 1; Storage allowance: 5 GB; Webhooks: No; API access: No; Custom branding: No
- **2 Codes** $78.0 (Lifetime Deal): Active projects: 25; Team members: 10; Client reviewers: Unlimited; Workspaces: 1; Storage allowance: 25 GB; Webhooks: Yes; API access: No; Custom branding: No
- **3 Codes** $117.0 (Lifetime Deal): Active projects: 100; Team members: 25; Client reviewers: Unlimited; Workspaces: 1; Storage allowance: 100 GB; Webhooks: Yes; API access: Yes; Custom branding: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `feedback-reviews` -> capability pool `forms_surveys` (capability-pools.md section 13)
- Owned tools in that pool (capabilities.csv): MetaSurvey [Med] Code-based x3 -> Plan 2

### Auto-scores (0-5)
- API/webhook/MCP in tier: **1** - Entry tier says: Webhooks: No; API access: No
- Real limits: **4** - 3/8 entry-tier items are No/0. Key: Active projects: 5; Team members: 2; Client reviewers: Unlimited; Workspaces: 1
- Vendor health: **0** - 0 reviews; founded 2026-10
- Price/budget fit: **3** - Entry $39 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What is included in the AppSumo lifetime deal?** Your AppSumo purchase gives you lifetime access to ReviseBerry based on the number of codes you redeem. You can stack up to three codes to unlock higher project limits, additional team members, increased storage, and advanced features without recurring subscription fees.
- **Do my clients need to create an account?** No! Simply share a secure guest review link with your client. They can leave contextual feedback, participate in conversations, approve work, or request changes without creating a ReviseBerry account.
- **What types of content can I review with ReviseBerry?** ReviseBerry supports live websites, images, multi-page PDFs, and videos. Leave comments directly on website elements, pin feedback onto creative assets, or add timestamp-specific comments to videos. Everything is organized within your project workspace.
- **How is ReviseBerry different from BugHerd or MarkUp.io?** ReviseBerry brings visual website feedback, creative asset reviews, team collaboration, and formal client approvals together in one platform. Our focus is helping freelancers and agencies manage the entire feedback process, from the first revision to final client sign-off, without juggling multiple 
- **Can I review websites that are still in development?** Yes! ReviseBerry supports live websites and HTTP password-protected staging environments. You can review entire websites or lock a project to a specific page, and switch between desktop, tablet, and mobile views to collect responsive design feedback.
- **What integrations does ReviseBerry support?** ReviseBerry supports Slack notifications and integrations with GitHub, Linear, and ClickUp for creating issues directly from feedback. Webhooks and public API access are also available on eligible plans, allowing you to connect ReviseBerry with your existing workflows.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 1 | |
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

_Next: read full Q&A with `python3 qa_fetch.py reviseberry` then `python3 qa_scan.py reviseberry`._
