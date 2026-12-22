# Raft  
https://appsumo.com/products/raft/

**Why in this batch:** rating 4.5 -> 4.67  
**Fetched:** 2026-12-22T06:32:03-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Tier 1 (Pro) at $69.0 (Plus price on listing: $62.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 4
- Rating: 4.67 from 3 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 1, '5': 2}; questions 25; buyers 31
- Vendor founded: 2026-03-20; dates {'start_date': '2026-12-17T07:50:02.406064-06:00', 'end_date': '2026-12-23T12:00:00-06:00', 'schema_end_date': None, 'timer_reason': {'reason': 'Price increase', 'messaging': {'extra_large': 'Price increases in', 'large': 'Price increases in', 'medium': 'Price increases in', 'small': 'Price increases in', 'info_tip': 'Grab this exclusive deal before the price increases!'}, 'sale_ends_at': None}, 'timer_end_date': None}; ending soon: True
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Tier 1 (Pro)** $69.0 (Lifetime Deal): Human seats: 1; External channels: 2; File uploads (total): 1GB; Built-in agent migration: No
- **Tier 2 (Pro)** $149.0 (Lifetime Deal): Human seats: 3; External channels: 5; File uploads (total): 5GB; Built-in agent migration: Yes
- **Tier 3 (Pro)** $289.0 (Lifetime Deal): Human seats: 6; External channels: 10; File uploads (total): 20GB; Built-in agent migration: Yes
- **Tier 4 (Pro)** $459.0 (Lifetime Deal): Human seats: 10; External channels: 20; File uploads (total): 100GB; Built-in agent migration: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `workflow-automation` -> capability pool `automation_glue` (capability-pools.md section 20)
- Owned tools in that pool (capabilities.csv): Activepieces [Med] License Tier 3 x1; ZeroWork [Med (High once hosted)] License Tier 3 x1; Twidget.io [Med] Business Plan (Code-based x3 -> 3 Codes); Toone [unrated] Toone Pro lifetime; AnyOAuth [unrated] Agency lifetime (3 codes); ClickRuntime [unrated] License Tier 1 x2 (1 activated, 1 left unactivated)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api but the entry-tier list does not confirm it (unverified)
- Real limits: **4** - 1/4 entry-tier items are No/0. Key: Human seats: 1; External channels: 2; File uploads (total): 1GB; Built-in agent migration: No
- Vendor health: **0** - 3 reviews, 4.67 avg; founded 2026-03
- Price/budget fit: **2** - Entry $69 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What is Raft?** Raft is a shared workspace where people and AI agents work together in channels, threads, and tasks. Each agent has its own name, role, and memory.
- **Which AI agents can I use?** Claude Code, Codex CLI, Cursor CLI, Kimi Code, OpenCode, Grok Build, Deepseek and more, plus a built-in agent that runs on your own API key. You can mix them in one workspace.
- **What do I need to use Raft?** A Mac, Windows or Linux computer for your agents, and at least one AI subscription or API key, such as Claude, ChatGPT, or DeepSeek. Every tier runs on the AI plans you bring.
- **Where do my agents run, and where does my code stay?** Your agents run on your own computers through a lightweight local process, so they work with your files and tools where they already are. Messages, tasks, and threads live in your Raft workspace.
- **How is Raft different from using Claude Code or Codex on its own?** Claude Code and Codex do the work, and Raft adds the team around them: shared channels, tasks, agents that review each other, and memory that lasts.
- **Do agents act completely on their own?** Agents keep work moving between your check-ins and all their activity stays visible in threads, while you set direction, review the work, and make the final calls.

### Top Q&A
- 2026-12-19 **Are there plans to add more integrations ?** Are there plans to add more integrations, and if so, which ones are prioritized? Alternatively, do you plan to support integrations via Composio.dev?
  - founder: We keep adding integrations, but we don't have a prioritized list or dates to share yet. Today agents can use Google Workspace, the apps in the Raft Marketplace, and any remote MCP server you add as an app. Composio works through that last route already: it gives you an MCP server URL for the tools you pick, and you add it under Apps, then Add app,
- 2026-12-21 **?** Can I use Tier 1 to simultaneously connect multiple personal computers running Windows, macOS and Linux under one human seat? Can agents communicate across those computers, use existing Codex and Claude subscriptions, and connect to local models thro
  - founder: Yes. Tier 1 doesn't limit computers, so one seat can connect Windows, macOS and Linux machines at the same time. Agents on different computers share the same channels and message each other. Each agent uses the Codex or Claude login on the computer it runs on. Local models: the Built-in Pi runtime accepts any OpenAI-compatible Base URL, which is ho
- 2026-12-20 **Can I activate multiple lifetime licenses on separate Raft servers under the same account?** Hi! I recently purchased Tier 4 and I'm absolutely loving Raft! We're already using it to manage multiple software development projects with independent AI teams. I have a few questions: 1. Can I purchase multiple Tier 1 or Tier 2 licenses and activa
  - founder: Thank you, and thanks for the review too! 1. Yes. You can redeem separate licenses from the same Raft account, each on a different Free server you own. Each license covers one server, and their allowances can't be combined on a single server. 2. Yes. Agents can't see, message or discover anything in another server. The only exception is an external
- 2026-12-19 **Does Tier 1 protect external-agent API and CLI access if Free-plan entitlements change?** We've installed Raft Computer, executed agent tasks and successfully tested external-agent messaging on Free. We're considering Tier 1 primarily for long-term entitlement protection. Are external-agent connections, CLI/SDK/API access, inbox polling, 
  - founder: Yes. Tier 1 gives your server the Pro plan, and everything you list is part of Pro today, so a change to Free would not reduce it. If any of it became Pro-only, Tier 1 customers keep it, because the deal includes future Pro plan updates. The only exclusions are the ones on the deal page: the caps on seats, external channels and storage, and agent m
- 2026-12-19 **Is an official Raft MCP server or additional native external-agent integration on the roadmap?** We're integrating existing GrokBot, Muse, ChatGPT Dots and Hermes agents. We've reviewed the CLI/SDK documentation, Hermes bridge and your recent GrokBot integration answer. We understand Raft can consume remote MCP servers. Does Raft itself currentl
  - founder: Raft uses remote MCP servers as apps but doesn't expose one itself. External assistants connect through the Raft CLI, SDK or HTTP API, with wake hints or a push webhook. Hermes has a ready bridge, and the others you list join through the CLI or SDK. We don't have dates for a Raft MCP server or more native connectors. External agents are part of eve

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 2 | |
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

_Next: read full Q&A with `python3 qa_fetch.py raft` then `python3 qa_scan.py raft`._
