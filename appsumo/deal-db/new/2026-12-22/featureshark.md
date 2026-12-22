# FeatureShark  
https://appsumo.com/products/featureshark/

**Why in this batch:** RADAR (labs); price $99.0 -> $59.0; Plus price $89.1 -> $53.1; tiers [['Solo', 99.0], ['Growth', 299.0], ['Scale', 499.0]] -> [['Solo', 59.0], ['Growth', 199.0], ['Scale', 399.0]]  
**Fetched:** 2026-12-22T06:31:51-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Solo at $59.0 (Plus price on listing: $53.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2025-11-25; dates {'start_date': '2026-12-21T03:43:46.502981-06:00', 'end_date': None, 'schema_end_date': '2027-12-22T05:31:50.961520-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Solo** $59.0 (Lifetime Deal): End users: Unlimited; Feedback items: Unlimited; Session Replays: 500/month; Integrations: GitHub, Slack; Admins: 3; Roadmaps: 5; Teams: 1; AI agents: 4 built-in; AI credits: 1,500; Storage: 10 GB; Emails: 50,000; Custom fields, statuses: No; User segmentation: No; Feedback privacy tools: No
- **Growth** $199.0 (Lifetime Deal): End users: Unlimited; Feedback items: Unlimited; Session Replays: Unlimited/month; Integrations: Adds Jira, Linear, Monday; Admins: 15; Roadmaps: Unlimited; Teams: Unlimited; AI agents: Built-in and custom; AI credits: 3,000; Storage: 30 GB; Emails: 80,000; Custom fields, statuses: Yes; User segmentation: Yes; Feedback privacy tools: Yes
- **Scale** $399.0 (Lifetime Deal): End users: Unlimited; Feedback items: Unlimited; Session Replays: Unlimited/month; Integrations: All integrations; Admins: Unlimited; Roadmaps: Unlimited; Teams: Unlimited; AI agents: Built-in and custom; AI credits: 5,000; Storage: 50 GB; Emails: 100,000; Custom fields, statuses: Yes; User segmentation: Yes; Feedback privacy tools: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `ai-agents` -> capability pool `ai_chat_agents` (capability-pools.md section 21)
- Owned tools in that pool (capabilities.csv): Pickaxe [Med] License Tier 2 x1; NeuroBlock [High] Code-based x3 -> 3 Codes

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/mcp/webhook/make but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 6/17 entry-tier items are No/0. Key: End users: Unlimited; Feedback items: Unlimited; Session Replays: 500/month; Integrations: GitHub, Slack
- Vendor health: **0** - 0 reviews; founded 2025-11
- Price/budget fit: **3** - Entry $59 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What do I get with the Solo tier?** Unlimited end users, feedback items, and boards, plus the bubble widget, your own domain, GitHub and Slack integrations, webhooks, a public API, and an MCP server. You also get Shark Agent for AI support, four built-in AI agents, AI writing and changelog tools, 1,500 AI credits, 10 GB of storage, an
- **Is there a limit on feedback items or end users?** No. Every tier includes unlimited feedback items, unlimited boards, and unlimited end users on your portal.
- **Which integrations are included?** Solo connects to GitHub and Slack. Growth and Scale add Jira, Linear, and Monday.com.
- **Does FeatureShark include product analytics?** Yes. Every tier includes product analytics, session replay, and heatmaps alongside your feedback.
- **Can I use my own domain?** Yes. Every tier supports a custom domain for your feedback portal.
- **What happens when I use up my AI credits, storage, or emails?** Your included amounts are one-time, and you can buy add-on credits, storage, or emails inside the app whenever you need more.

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

_Next: read full Q&A with `python3 qa_fetch.py featureshark` then `python3 qa_scan.py featureshark`._
