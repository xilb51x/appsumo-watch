# Stride  
https://appsumo.com/products/stride/

**Why in this batch:** NEW deal  
**Fetched:** 2026-12-19T06:32:48-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Tier 1 (Starter) at $69.0 (Plus price on listing: $62.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 4
- Rating: 5.00 from 1 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 1}; questions 11; buyers 7
- Vendor founded: 2026-02-16; dates {'start_date': '2026-12-18T07:50:02.340300-06:00', 'end_date': '2026-12-23T12:00:00-06:00', 'schema_end_date': None, 'timer_reason': {'reason': 'Price increase', 'messaging': {'extra_large': 'Price increases in', 'large': 'Price increases in', 'medium': 'Price increases in', 'small': 'Price increases in', 'info_tip': 'Grab this exclusive deal before the price increases!'}, 'sale_ends_at': None}, 'timer_end_date': None}; ending soon: True
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Tier 1 (Starter)** $69.0 (Lifetime Deal): AI credits per month: 100; Projects: 5; Users: 1; File storage: 1 GB; API keys & AI agent connections: 3; Outbound webhooks: 1; Audit log: No
- **Tier 2 (Starter)** $149.0 (Lifetime Deal): AI credits per month: 300; Projects: 15; Users: 1; File storage: 3 GB; API keys & AI agent connections: 6; Outbound webhooks: 3; Audit log: No
- **Tier 3 (Pro)** $299.0 (Lifetime Deal): AI credits per month: 800; Projects: Unlimited; Users: 5; File storage: 5 GB; API keys & AI agent connections: 10; Outbound webhooks: 10; Audit log: Yes
- **Tier 4 (Pro)** $599.0 (Lifetime Deal): AI credits per month: 1600; Projects: Unlimited; Users: 10; File storage: 10 GB; API keys & AI agent connections: 20; Outbound webhooks: 15; Audit log: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `dev-utilities` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **5** - Entry tier lists: API keys & AI agent connections: 3; Outbound webhooks: 1
- Real limits: **4** - 1/7 entry-tier items are No/0. Key: AI credits per month: 100; Projects: 5; Users: 1; File storage: 1 GB
- Vendor health: **0** - 1 reviews, 5.00 avg; founded 2026-02
- Price/budget fit: **2** - Entry $69 vs ~$100 November discretionary (no business tool budget); refund 60 days
- Unanswered top questions: 3

### FAQ (first 6)
- **What is Stride?** Stride is an AI software delivery workspace where product, design, engineering, and QA work live in one connected record that people and coding agents share.
- **Does Stride write code for me?** No. Stride produces the plan, including stories, tests, architecture decisions, and diagrams, and your coding agent, like Claude Code, Cursor, or Codex, uses it to write the code.
- **Which coding agents can connect to Stride?** Claude Code, Cursor, and OpenAI Codex connect through Stride's MCP server, and agent reads and writes over MCP don't use AI credits.
- **What are the four modules?** Plan covers stories and acceptance criteria, Design covers screens and diagrams, Optimize covers process mapping and analysis, and Verify covers test cases and results.
- **Can I migrate from Jira?** Yes. Every tier imports a Jira Cloud project and keeps it in two-way sync for 30 days while your team moves, and a CSV importer with column mapping and preview brings in work from other tools.
- **How do AI credits work?** Each tier includes a monthly AI credit allowance for in-app AI features, and the AI usage log lists every AI call with the credits it used.

### Top Q&A
- 2026-12-19 **External UI Creation, JSON Backups, Project Restoration and Reusable Project Slots** Thanks Kunal! A few follow-ups: 1. Can Claude/Qwen create entirely new native editable UI mockups via API/MCP without credits, including creating blank canvases and populating layers? 2. Does JSON export include complete UI designs, layers, styling, 
  - (no founder reply)
- 2026-12-19 **BYOK** Are there any plans to support BYOK instead of the currently monthly AI Keys? Your product sounds interesting, but I don't want to be limited by such things.
  - (no founder reply)
- 2026-12-19 **Do you have any plans to integrate AppSumo AI agent platforms like Rerrun or raft.build into your platform?** 
  - (no founder reply)
- 2026-12-19 **Existing build** Can you link up an existing build so to analyse what is there, so like a completed website. Then it tidy it up and you can add features to your existing? Or does this only work from. Blank out of the box.?
  - founder: Hey Adam, no blank page needed. Bring what you've already built. There are two ways. 1. Let your coding agent do it Add Stride to Claude Code, Codex or Claude. It's a plugin or connector, you sign in once, and there are no keys to copy. Then point it at your repo and say "read this codebase and document it in Stride." Stride gives your agent 134+ M
- 2026-12-18 **Do you plan to include EU data residency? For which Tiers?** 
  - founder: Hey attirailweb, straight answer: not today, on any tier. Everything is stored in the US right now. That's true for all four AppSumo tiers and for our monthly plans. EU data residency is on our roadmap. I don't have a date, and I won't give you one I can't keep. It's planned for our Enterprise plan first, so please don't pick a tier today counting 

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 5 | |
| Real limits | 10 | 4 | |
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

_Next: read full Q&A with `python3 qa_fetch.py stride` then `python3 qa_scan.py stride`._
