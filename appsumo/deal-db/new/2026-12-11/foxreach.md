# FoxReach  
https://appsumo.com/products/foxreach/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-11T23:25:14-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Starter at $59.0 (Plus price on listing: $53.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 6
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-02-02; dates {'start_date': '2026-12-11T14:20:56.345782-06:00', 'end_date': None, 'schema_end_date': '2027-12-11T21:58:43.268001-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Starter** $59.0 (Lifetime Deal): Emails sent per month: 15,000; Contacts: 5,000; Warmed email accounts: 10; Workspaces: 1; Team seats: 1; AI credits per month: 1,000; Agency client area: No; Support: Email
- **Professional** $159.0 (Lifetime Deal): Emails sent per month: 40,000; Contacts: 20,000; Warmed email accounts: 40; Workspaces: 2; Team seats: 5; AI credits per month: 4,000; Agency client area: No; Support: Priority
- **Growth** $399.0 (Lifetime Deal): Emails sent per month: 100,000; Contacts: 50,000; Warmed email accounts: 100; Workspaces: 3; Team seats: 15; AI credits per month: 10,000; Agency client area: No; Support: Priority
- **Scale** $599.0 (Lifetime Deal): Emails sent per month: 200,000; Contacts: 100,000; Warmed email accounts: 200; Workspaces: 5; Team seats: 25; AI credits per month: 25,000; Agency client area: No; Support: Priority
- **Agency** $799.0 (Lifetime Deal): Emails sent per month: 400,000; Contacts: Unlimited; Warmed email accounts: Unlimited; Workspaces: 15; Team seats: Unlimited; AI credits per month: 50,000; Agency client area: Yes; Support: Dedicated
- **Enterprise** $1199.0 (Lifetime Deal): Emails sent per month: 800,000; Contacts: Unlimited; Warmed email accounts: Unlimited; Workspaces: 25; Team seats: Unlimited; AI credits per month: 100,000; Agency client area: Yes; Support: Dedicated

### Pre-fill: overlap and gap
- AppSumo subcategory `cold-email` -> capability pool `email_sending` (capability-pools.md section 6)
- Owned tools in that pool (capabilities.csv): SendFox [High] License Tier 1 x1; SendFox Tier 1 - Plus Exclusive x1

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/mcp/webhook but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 1/8 entry-tier items are No/0. Key: Emails sent per month: 15,000; Contacts: 5,000; Warmed email accounts: 10; Workspaces: 1
- Vendor health: **0** - 0 reviews; founded 2026-02
- Price/budget fit: **3** - Entry $59 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Is this really lifetime access?** Yes. You pay once and keep your plan and its limits for the life of the product.
- **Do I need to bring my own mailboxes and domains?** Yes. You connect your own mailboxes, and FoxReach warms them up and sends through them. You can also buy ready mailboxes in the app, billed separately.
- **What happens when I reach a limit in my plan?** You get a notice as you approach it. Once reached, sending pauses until the limit resets, and nothing is deleted.
- **Is warmup included?** Yes. Warmup is built in for every connected mailbox, up to the number of email accounts in your plan.
- **How fast can I start sending?** A first campaign can be live in under 10 minutes. We recommend letting warmup run for two weeks first for the best inbox placement.
- **Can the AI assistant change my campaigns without asking?** No. Fenn, the built in assistant, can read your workspace, but anything that creates, edits, sends or starts a campaign waits for your approval.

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

_Next: read full Q&A with `python3 qa_fetch.py foxreach` then `python3 qa_scan.py foxreach`._
