# Ext0 - Website feedback, bug reporting, and more  
https://appsumo.com/products/ext0-website-feedback-bug-reporting-and-more/

**Why in this batch:** RADAR (labs); price $59.0 -> $40.0; Plus price $53.1 -> $36.0; tiers [['Starter', 59.0], ['Growth', 179.0], ['Business', 399.0], ['Enterprise', 999.0]] -> [['Starter', 40.0], ['Growth', 100.0], ['Business', 200.0], ['Enterprise', 500.0]]  
**Fetched:** 2026-12-22T06:31:50-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Starter at $40.0 (Plus price on listing: $36.0)
- Refund window: 60 days; redeem within: 60 days; max stack: 4
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2008-01-08; dates {'start_date': '2026-12-20T12:13:41.400119-06:00', 'end_date': None, 'schema_end_date': '2027-12-22T05:31:49.903541-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Starter** $40.0 (Lifetime Deal): Workspaces: 1; Team members: 1; API access: No; Remove branding: No; Integrations: No; Widget views / month: 20,000; Webhooks: No; Survey responses / month: 500; Support: Email
- **Growth** $100.0 (Lifetime Deal): Workspaces: 10; Team members: 5; API access: Yes; Remove branding: Yes; Integrations: No; Widget views / month: 100,000; Webhooks: No; Survey responses / month: 5,000; Support: Email
- **Business** $200.0 (Lifetime Deal): Workspaces: Unlimited; Team members: 25; API access: Yes; Remove branding: Yes; Integrations: Yes; Widget views / month: 500,000; Webhooks: Yes; Survey responses / month: 25,000; Support: Priority email
- **Enterprise** $500.0 (Lifetime Deal): Workspaces: Unlimited; Team members: Unlimited; API access: Yes; Remove branding: Yes; Integrations: Yes; Widget views / month: Unlimited; Webhooks: Yes; Survey responses / month: Unlimited; Support: Dedicated

### Pre-fill: overlap and gap
- AppSumo subcategory `feedback-reviews` -> capability pool `forms_surveys` (capability-pools.md section 13)
- Owned tools in that pool (capabilities.csv): MetaSurvey [Med] Code-based x3 -> Plan 2

### Auto-scores (0-5)
- API/webhook/MCP in tier: **1** - Entry tier says: API access: No; Webhooks: No
- Real limits: **3** - 4/9 entry-tier items are No/0. Key: Workspaces: 1; Team members: 1; API access: No; Remove branding: No
- Vendor health: **2** - 0 reviews; founded 2008-01
- Price/budget fit: **3** - Entry $40 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **How long does installation take?** Most teams are live in under five minutes: create a workspace, paste one script tag before the closing body tag, and the launcher appears. A hosted portal URL works even without installing anything.
- **Will the widget slow down my site?** The loader is a small vanilla script that loads asynchronously. The full interface only loads inside an isolated iframe when someone opens it or a targeted survey needs to appear.
- **Can customers participate without creating an account?** Yes. You decide per workspace whether guests can view, vote, post and comment, or whether a verified email or your own single sign-on is required.
- **Do I need a credit card for the trial?** No. Your first workspace starts with a trial without payment details. When it ends you continue on the Free plan unless you choose a paid plan, and your data is preserved.
- **What happens to my data if I downgrade?** Ext0 never silently deletes your data after a downgrade. Content above Free plan limits becomes read-only, stays exportable, and is unlocked again when you upgrade.
- **Does it work with the tools my team uses?** Yes. On the Business and Enterprise plans, new feedback, comments and bug reports can go to Asana, Slack, Jira, Trello, ClickUp, monday.com, Todoist, Wrike or TickTick automatically. On the same plans, webhooks also send events to your own server, Zapier, Make or n8n.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 1 | |
| Real limits | 10 | 3 | |
| Vendor health | 10 | 2 | |
| Passive fit | 15 |  | |
| Bots that would use it | 5 |  | |
| Side-hustle angle | 5 |  | |
| Price/budget fit | 10 | 3 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py ext0-website-feedback-bug-reporting-and-more` then `python3 qa_scan.py ext0-website-feedback-bug-reporting-and-more`._
