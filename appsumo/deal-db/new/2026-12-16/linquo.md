# Linquo  
https://appsumo.com/products/linquo/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-16T06:31:29-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Pro at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2024-04-20; dates {'start_date': '2026-12-16T03:27:08.181329-06:00', 'end_date': None, 'schema_end_date': '2027-12-16T05:31:29.170185-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Pro** $49.0 (Lifetime Deal): Agents: 3; Workspaces: 1; Conversations: Unlimited; AI agent replies: 300/mo; Channels: Website, Messenger, Instagram; Campaign emails: 1,000/mo; Portal on own domain: No; Chat history: 1 year
- **Pro+** $129.0 (Lifetime Deal): Agents: 10; Workspaces: 3; Conversations: Unlimited; AI agent replies: 1,000/mo; Channels: + WhatsApp, SMS; Campaign emails: 5,000/mo; Portal on own domain: No; Chat history: Forever
- **Team** $249.0 (Lifetime Deal): Agents: Unlimited; Workspaces: 10; Conversations: Unlimited; AI agent replies: 3,000/mo; Channels: Every channel; Campaign emails: 15,000/mo; Portal on own domain: Yes; Chat history: Forever

### Pre-fill: overlap and gap
- AppSumo subcategory `live-chat` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **0** - No API, webhook or MCP mentioned for this deal
- Real limits: **5** - 1/8 entry-tier items are No/0. Key: Agents: 3; Workspaces: 1; Conversations: Unlimited; AI agent replies: 300/mo
- Vendor health: **1** - 0 reviews; founded 2024-04
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Is this really a one-time payment?** Yes. You pay once on AppSumo and keep your plan for life. There is no subscription and nothing to renew.
- **What happens if I ask for a refund?** AppSumo gives you 60 days to get your money back. After a refund, your workspaces move to Linquo's Free plan.
- **Does one license cover all my workspaces?** Yes, up to your tier's limit: 1 workspace on Pro, 3 on Pro+ and 10 on Team. Workspaces you create later are covered too.
- **What counts as an AI reply?** Each message the AI agent sends to a customer counts toward your plan's monthly limit: 300 on Pro, 1,000 on Pro+ and 3,000 on Team. The count starts over every month.
- **Is there a mobile app?** Yes, Linquo has iOS and Android apps so teams can reply from anywhere with instant notifications.
- **What channels does Linquo support?** Linquo unifies website live chat, WhatsApp, Instagram, Messenger and SMS into one inbox, depending on plan.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 0 | |
| Real limits | 10 | 5 | |
| Vendor health | 10 | 1 | |
| Passive fit | 15 |  | |
| Bots that would use it | 5 |  | |
| Side-hustle angle | 5 |  | |
| Price/budget fit | 10 | 3 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py linquo` then `python3 qa_scan.py linquo`._
