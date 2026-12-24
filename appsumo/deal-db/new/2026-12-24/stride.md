# Stride  
https://appsumo.com/products/stride/

**Why in this batch:** price $69.0 -> $79.0; Plus price $62.1 -> $71.1; end date 2026-12-23T18:00:00Z -> None; tiers [['Tier 1 (Starter)', 69.0], ['Tier 2 (Starter)', 149.0], ['Tier 3 (Pro)', 299.0], ['Tier 4 (Pro)', 599.0]] -> [['Tier 1 (Starter)', 79.0], ['Tier 2 (Starter)', 159.0], ['Tier 3 (Pro)', 319.0], ['Tier 4 (Pro)', 599.0]]  
**Fetched:** 2026-12-24T06:32:13-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Tier 1 (Starter) at $79.0 (Plus price on listing: $71.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 4
- Rating: 5.00 from 1 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 1}; questions 21; buyers 47
- Vendor founded: 2026-02-16; dates {'start_date': '2026-12-23T12:00:00-06:00', 'end_date': None, 'schema_end_date': '2027-12-24T04:55:09.861866-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Tier 1 (Starter)** $79.0 (Lifetime Deal): AI credits per month: 100; Projects: 5; Users: 1; File storage: 1 GB; API keys & AI agent connections: 3; Outbound webhooks: 1; Audit log: No
- **Tier 2 (Starter)** $159.0 (Lifetime Deal): AI credits per month: 300; Projects: 15; Users: 1; File storage: 3 GB; API keys & AI agent connections: 6; Outbound webhooks: 3; Audit log: No
- **Tier 3 (Pro)** $319.0 (Lifetime Deal): AI credits per month: 800; Projects: Unlimited; Users: 5; File storage: 5 GB; API keys & AI agent connections: 10; Outbound webhooks: 10; Audit log: Yes
- **Tier 4 (Pro)** $599.0 (Lifetime Deal): AI credits per month: 1600; Projects: Unlimited; Users: 10; File storage: 10 GB; API keys & AI agent connections: 20; Outbound webhooks: 15; Audit log: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `dev-utilities` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **5** - Entry tier lists: API keys & AI agent connections: 3; Outbound webhooks: 1
- Real limits: **4** - 1/7 entry-tier items are No/0. Key: AI credits per month: 100; Projects: 5; Users: 1; File storage: 1 GB
- Vendor health: **0** - 1 reviews, 5.00 avg; founded 2026-02
- Price/budget fit: **2** - Entry $79 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What is Stride?** Stride is one workspace where you plan, design, and test software, and where your AI coding agents read that plan before they build. Think of your AI coding tool as the builder and Stride as the blueprint.
- **Which seven tools does Stride replace?** The seven a software team usually pays for separately: an issue tracker, a docs wiki, a diagramming tool, a UI design tool, a process mapping tool, a test management tool, and an AI writing assistant. In Stride they share one record, so nothing gets lost between them.
- **Do I need to be a developer to use Stride?** No. You describe what you want in plain English, or upload a doc, and Stride turns it into a plan. Your AI builder follows that plan, and every story has a Copy prompt button you can paste into any AI tool.
- **Does Stride write code for me?** No. Stride produces the plan, including stories, tests, architecture decisions, and diagrams, and your coding agent, like Claude Code, Cursor, or Codex, uses it to write the code.
- **Which coding agents can connect to Stride?** Claude Code, Cursor, and OpenAI Codex connect through Stride's MCP server, and so can other tools that support MCP. Agent reads and writes over MCP don't use AI credits. Credits are only used when you ask Stride's own AI to generate something.
- **Does it work with a project I've already built?** Yes. Connect a GitHub repository or upload your code, and Stride's Modernize feature maps what is there and turns it into a backlog, using AI credits. Or point your own coding agent at the repo and have it document the project in Stride over MCP, which uses no credits.

### Top Q&A
- 2026-12-24 **All 4 modules 12 Language !** Which 12 languages does Stride support? Is Thai included? If my language isn’t one of the 12, can I still use Stride and enter requirements in my own language?
  - founder: Hey Anakin, Thai isn't one of the 12 yet, but you can still write your requirements in Thai. The 12 are English, Spanish, French, German, Italian, Portuguese, Russian, Arabic, Hindi, Chinese (Simplified), Japanese and Korean. Those are the languages for the menus and buttons, so you'd use Stride itself in English or one of the others. What you type
- 2026-12-23 **Customer data access, IP protection and zero-knowledge encryption** Hi, Having reviewed your Privacy Policy, particularly Sections 2, 3, 4 and 7, could you clarify: 1. Can founders, developers or administrators access customer projects, SaaS concepts, architecture diagrams, documents and AI conversations? 2. Is expli
  - founder: Hi Marcus, Thanks for raising these questions. We completely understand that protecting your intellectual property is critical, especially when you're building proprietary AI and SaaS products. Here's our approach: 1. Data Access: Customer projects, documents and AI conversations are treated as confidential. Access is restricted to authorized perso
- 2026-12-23 **Can I use Stride while building my own internal task and agent hub?** Hello! I just bought Tier 3 and haven't activated it yet. Your terms say customers can't use Stride to build a directly competitive product. I'm in the process of building a hub for my own business that includes streamlined tasks and AI agents, and I
  - founder: Hi! Thanks for purchasing Stride. Great to have you on board! To answer your questions directly: 1. Does your intended use break the rule? No. Based on what you've described, using Stride to plan projects, manage client work, streamline your business operations, and build an internal task and AI agent hub is perfectly fine. 2. What do we consider d
- 2026-12-21 **!** Can multiple Codex and Claude Code agents work on the same project simultaneously through MCP without consuming AI credits? Can I export all project data, requirements, diagrams and test cases if Stride shuts down?
  - founder: Hey Chris, yes to both. You can point several Codex and Claude Code agents at the same project at once. Each one connects over MCP and reads and writes the same issues, tests, docs, diagrams and designs. Assign each agent its own issues so two of them don't pick up the same one. None of that uses Stride credits. Your agents run on your own Claude a
- 2026-12-21 **Did I tested right?** Hi! I had coding agents build 9 small invented requests from one document, with and without Stride. I imported it with "Stick to my document" on, applied everything unedited, and agents worked over MCP with the /stride:next and /stride:done steps. Cl
  - founder: Hey Frank, you ran it the right way. Unedited, straight from the document, is exactly how Stride is meant to be used, and no, you shouldn't have to review every criterion by hand. I'd love for you to run it once more, like this: 1. Start a fresh project, so nothing carries over from the first run. 2. Import the same document with "Stick to my docum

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
