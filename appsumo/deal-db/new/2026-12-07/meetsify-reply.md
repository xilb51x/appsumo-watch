# Meetsify Reply  
https://appsumo.com/products/meetsify-reply/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-07T06:31:32-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: License Tier 1 at $69.0 (Plus price on listing: $62.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-07-20; dates {'start_date': '2026-12-06T21:06:24.396240-06:00', 'end_date': None, 'schema_end_date': '2027-12-07T05:31:31.970626-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **License Tier 1** $69.0 (Lifetime Deal): Workspaces: 1; Active AI agents: 3
- **License Tier 2** $149.0 (Lifetime Deal): Workspaces: 3; Active AI agents: 10
- **License Tier 3** $299.0 (Lifetime Deal): Workspaces: 15; Active AI agents: 50

### Pre-fill: overlap and gap
- AppSumo subcategory `cold-email` -> capability pool `email_sending` (capability-pools.md section 6)
- Owned tools in that pool (capabilities.csv): SendFox [High] License Tier 1 x1; SendFox Tier 1 - Plus Exclusive x1

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/2 entry-tier items are No/0. Key: Workspaces: 1; Active AI agents: 3
- Vendor health: **0** - 0 reviews; founded 2026-07
- Price/budget fit: **2** - Entry $69 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What does Meetsify Reply do?** It answers the replies your Instantly or EmailBison campaigns get, in your voice and from your offer, FAQ and documents, usually within a minute and 24/7. With Cal.com or Calendly connected it offers 2 real times and books the call when the lead says yes.
- **Which cold email tools does it connect to?** Instantly and EmailBison, each connected with your own API key. Replies from both land in one inbox.
- **Does it send replies automatically?** Yes, by default. Every new agent answers on its own within about 2 minutes, 24/7, as long as the reply meets the confidence and intent thresholds you set. If you would rather approve replies first, switch the agent to draft mode in 1 click.
- **How does meeting booking work?** Connect Cal.com or Calendly and the agent offers 2 open times in the lead's time zone, then books the call when the lead picks one. Without a calendar it never invents a time and asks the lead what suits them instead.
- **Which AI model does it use?** Your own OpenAI, Anthropic or OpenRouter key, so you pick the model. You pay the provider directly at their price and we never mark it up.
- **What is the difference between the tiers?** Every tier has every feature. Tier 1 covers 1 workspace and 3 active agents, Tier 2 covers 3 workspaces and 10 agents, and Tier 3 covers 15 workspaces and 50 agents.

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
| Price/budget fit | 10 | 2 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py meetsify-reply` then `python3 qa_scan.py meetsify-reply`._
