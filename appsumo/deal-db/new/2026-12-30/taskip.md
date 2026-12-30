# Taskip  
https://appsumo.com/products/taskip/

**Why in this batch:** price $69.0 -> $79.0; Plus price $62.1 -> $71.1; end date 2026-12-29T18:00:00Z -> None; tiers [['License Tier 1', 69.0], ['License Tier 2', 149.0], ['License Tier 3', 339.0], ['License Tier 4', 589.0]] -> [['License Tier 1', 79.0], ['License Tier 2', 149.0], ['License Tier 3', 339.0], ['License Tier 4', 589.0]]  
**Fetched:** 2026-12-30T06:32:05-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: License Tier 1 at $79.0 (Plus price on listing: $71.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 4
- Rating: 5.00 from 3 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 3}; questions 2; buyers 16
- Vendor founded: 2024-04-04; dates {'start_date': '2026-12-29T12:00:00-06:00', 'end_date': None, 'schema_end_date': '2027-12-30T05:23:59.109677-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **License Tier 1** $79.0 (Lifetime Deal): Workspaces: 1; Team members: 1; Total storage: 100GB; Monthly AI credits: 200; Sales pipeline & leads: 3,000; Service catalog packages: 6; Workflow automation: 500 per month; Max file upload: 100 MB; White-label & domain: No; Webhooks & APIs: No; Clients managed & orders: Unlimited
- **License Tier 2** $149.0 (Lifetime Deal): Workspaces: 2; Team members: 10; Total storage: 250GB; Monthly AI credits: 1,000; Sales pipeline & leads: Unlimited; Service catalog packages: 12; Workflow automation: 2,000 per month; Max file upload: 250 MB; White-label & domain: No; Webhooks & APIs: No; Clients managed & orders: Unlimited
- **License Tier 3** $339.0 (Lifetime Deal): Workspaces: 3; Team members: 25; Total storage: 500GB; Monthly AI credits: 4,000; Sales pipeline & leads: Unlimited; Service catalog packages: 50; Workflow automation: 10,000 per month; Max file upload: 500 MB; White-label & domain: Yes; Webhooks & APIs: Yes; Clients managed & orders: Unlimited
- **License Tier 4** $589.0 (Lifetime Deal): Workspaces: 5; Team members: 50; Total storage: 1TB; Monthly AI credits: 10,000; Sales pipeline & leads: Unlimited; Service catalog packages: 100; Workflow automation: Unlimited per month; Max file upload: 1 GB; White-label & domain: Yes; Webhooks & APIs: Yes; Clients managed & orders: Unlimited

### Pre-fill: overlap and gap
- AppSumo subcategory `client-management` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **1** - Entry tier says: Webhooks & APIs: No
- Real limits: **5** - 2/11 entry-tier items are No/0. Key: Workspaces: 1; Team members: 1; Total storage: 100GB; Monthly AI credits: 200
- Vendor health: **1** - 3 reviews, 5.00 avg; founded 2024-04
- Price/budget fit: **2** - Entry $79 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What exactly is Taskip and who is it built for?** Taskip is an all-in-one client portal and business management platform for agencies, freelancers and service businesses. It brings CRM, proposals, invoicing, projects, documents and client communication together in one place.
- **How does client access work, and do clients need to pay?** No. Clients join your portal free through an invitation link and never use a paid seat. They can follow project progress, view shared documents and pay their invoices online.
- **Can I white-label Taskip with my own brand?** Yes, on License Tiers 3 and 4. They include white-label branding and a custom domain, so the client portal runs under your own logo, colors and domain.
- **Does Taskip have an AI assistant?** Yes. Taspi is the built-in AI agent. It can create invoices, add leads, draft responses and summarize client conversations, and it asks you to confirm before taking an action. Each tier includes a monthly allowance of AI credits.
- **What is the Taskip MCP server?** Taskip offers an MCP (Model Context Protocol) server, so AI assistants like Claude can connect to your workspace to look up clients, create tasks, draft invoices and manage projects.
- **Which payment gateways can my clients use?** Every tier in this deal includes Stripe and PayPal, so clients can pay invoices online through your own accounts.

### Top Q&A
- 2026-12-29 **AI-first client portal for agencies — where does the AI actually help day to day, and can clients pay invoices** inside the portal without creating another account?
  - founder: Taskip makes agency management easier by combining a built-in AI agent, MCP integration, and a client-friendly portal. Here's how it works in practice. 1. Use Taspi AI for everyday agency tasks Taskip comes with Taspi AI, a built-in AI agent that helps you work more efficiently without manually navigating every section of your workspace. For exampl
- 2026-12-22 **Tier 1 or Tier 3 for two brands? WhatsApp, email and Claude (MCP)** Hi! I run two websites (two brands, two domains) and want Taskip as one hub for CRM, email and WhatsApp, working with Claude. I'm choosing between Tier 1 and Tier 3. 1. Through the MCP server, can Claude both read AND send emails and WhatsApp message
  - founder: Hi! Thanks for your interest in Taskip. Happy to clarify your questions! 1. MCP – Read and Send Emails & WhatsApp: Yes, MCP is included in every tier. Claude can interact with Taskip through MCP. For WhatsApp functionality, you'll need to have the separate WhatsApp add-on activated. 2. Claude Compatibility: Yes, MCP works with Claude on both web an

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 1 | |
| Real limits | 10 | 5 | |
| Vendor health | 10 | 1 | |
| Passive fit | 15 |  | |
| Bots that would use it | 5 |  | |
| Side-hustle angle | 5 |  | |
| Price/budget fit | 10 | 2 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py taskip` then `python3 qa_scan.py taskip`._
