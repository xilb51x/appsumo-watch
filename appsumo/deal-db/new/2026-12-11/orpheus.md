# Orpheus  
https://appsumo.com/products/orpheus/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-11T23:25:19-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $69.0 (Plus price on listing: $62.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 1
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-08-18; dates {'start_date': '2026-12-11T12:31:21.010904-06:00', 'end_date': None, 'schema_end_date': '2027-12-11T22:25:18.663334-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $69.0 (Lifetime Deal): Seats: 1 seat; Claude accounts: 1 Claude account; AI agent control room: Yes; Usage limit tracking: Yes; Tasks and rooms: Yes; Phone access: Yes; Lifetime access: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `remote-collaboration` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions mcp/make but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/7 entry-tier items are No/0. Key: Seats: 1 seat; Claude accounts: 1 Claude account
- Vendor health: **0** - 0 reviews; founded 2026-08
- Price/budget fit: **2** - Entry $69 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Does Orpheus include an AI subscription?** Not as a subscription. Your first agents can run in the Orpheus cloud, with $10 of AI use included for 7 days. $0 today. A card is required to start, then you pay $39 per seat a month from the end of the 7 days unless you cancel. After that you connect the AI subscriptions you already pay for (Claud
- **What does auto-move do?** It is for Claude Code accounts. When an account reaches your threshold of its weekly limit, or is on track to run out before it resets, Auto-move moves idle agents off it onto the connected account with the most room. You set one threshold for the workspace and can turn it off.
- **Can Orpheus run commands on my machine?** No. The connector types into tmux sessions that your policy exposes, and sends a short list of keys. There is no message in the protocol that runs a command.
- **Does it work with the agents I already have running?** Yes, if they run inside tmux. The connector finds Claude Code, Codex and OpenCode sessions on its own. Nothing about how you start or use them changes.
- **Can I invite other people?** Yes. Guests in a Room are free and do not use a seat. Members join your workspace with a role you pick: viewers read, operators also type to agents, admins also manage servers and settings. Each member is one seat.
- **Can I keep each client's agents apart?** Yes. Make one workspace per client and switch between them from the workspace menu. Each workspace has its own computers, members, budgets, tasks and plan.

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

_Next: read full Q&A with `python3 qa_fetch.py orpheus` then `python3 qa_scan.py orpheus`._
