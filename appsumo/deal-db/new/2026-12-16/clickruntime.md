# ClickRuntime  
https://appsumo.com/products/clickruntime/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-16T15:23:54-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: License Tier 1 at $59.0 (Plus price on listing: $53.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2022-12-16; dates {'start_date': '2026-12-16T10:57:16.729831-06:00', 'end_date': None, 'schema_end_date': '2027-12-16T14:23:54.068770-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **License Tier 1** $59.0 (Lifetime Deal): Runs per month: 3000; AI credits: 500K in, 60K out/mo (Total 2M in, 400K out lifetime)
- **License Tier 2** $139.0 (Lifetime Deal): Runs per month: 10000; AI credits: 750K in, 100K out/mo (Total 5M in, 1M out lifetime)
- **License Tier 3** $249.0 (Lifetime Deal): Runs per month: 30000; AI credits: 1M in, 150K out/mo (Total 9M in, 1.8M out lifetime)

### Pre-fill: overlap and gap
- AppSumo subcategory `workflow-automation` -> capability pool `automation_glue` (capability-pools.md section 20)
- Owned tools in that pool (capabilities.csv): Activepieces [Med] License Tier 3 x1; ZeroWork [Med (High once hosted)] License Tier 3 x1; Twidget.io [Med] Business Plan (Code-based x3 -> 3 Codes)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/mcp/webhook/zapier but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/2 entry-tier items are No/0. Key: Runs per month: 3000; AI credits: 500K in, 60K out/mo (Total 2M in, 400K out lifetime)
- Vendor health: **1** - 0 reviews; founded 2022-12
- Price/budget fit: **3** - Entry $59 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What is ClickRuntime?** A place for your AI assistant's automations to run. You ask ChatGPT, Claude or another assistant for a job like 'every hour, check this page and Slack me if it changed'. The assistant writes a small Python script, deploys and tests it, and ClickRuntime runs it on a schedule or when a webhook arrives
- **Which AI assistants work with it?** Any assistant that supports MCP connectors with sign-in: ChatGPT, Claude, Claude Code, Cursor and other MCP clients. Coding assistants with a terminal, such as Claude Code or Codex, can also use the ClickRuntime CLI or API instead.
- **Do I need to know how to code?** No. The assistant writes the script. You describe the outcome, allow each step in your assistant, and add any keys in the ClickRuntime dashboard.
- **How is it different from scheduled prompts in my AI app?** Scheduled prompts re-run a prompt and answer inside the chat. ClickRuntime runs real code that calls other services with your keys, reacts to webhooks, delivers results by email, Slack or any API, and remembers what it saw on earlier runs.
- **Can an automation remember things between runs?** Yes. Each automation keeps its own state between runs, so it can act only on new or changed items.
- **Can an automation use AI?** Yes. Scripts can call a fast AI model through ClickRuntime to classify, summarise or extract from text, with no API key of your own needed. Each tier includes monthly AI up to a lifetime allowance.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 2 | |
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

_Next: read full Q&A with `python3 qa_fetch.py clickruntime` then `python3 qa_scan.py clickruntime`._
