# Smart MCP  
https://appsumo.com/products/smart-mcp/

**Why in this batch:** RADAR (labs); price $49.0 -> $79.0; Plus price $44.1 -> $71.1; tiers [['1 Code', 49.0], ['2 Codes', 98.0], ['3 Codes', 147.0]] -> [['1 Code', 79.0], ['2 Codes', 158.0], ['3 Codes', 237.0]]  
**Fetched:** 2026-12-10T12:12:23-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $79.0 (Plus price on listing: $71.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: 5.00 from 5 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 5}; questions 23; buyers 77
- Vendor founded: 2026-09-16; dates {'start_date': '2026-11-11T10:14:26.128668-06:00', 'end_date': None, 'schema_end_date': '2027-12-10T11:12:22.721409-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $79.0 (Lifetime Deal): Site limit: 3
- **2 Codes** $158.0 (Lifetime Deal): Site limit: 10
- **3 Codes** $237.0 (Lifetime Deal): Site limit: 20

### Pre-fill: overlap and gap
- AppSumo subcategory `chatbots` -> capability pool `ai_chat_agents` (capability-pools.md section 21)
- Owned tools in that pool (capabilities.csv): Pickaxe [Med] License Tier 2 x1; NeuroBlock [High] Code-based x3 -> 3 Codes

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/mcp/make but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/1 entry-tier items are No/0. Key: Site limit: 3
- Vendor health: **1** - 5 reviews, 5.00 avg; founded 2026-09
- Price/budget fit: **2** - Entry $79 vs ~$100 November discretionary (no business tool budget); refund 60 days

> AppSumo review summary: Customers appreciate Smart MCP, praising its seamless integration with WordPress, the ability to manage multiple sites effortlessly, and the significant time savings it offers for editing and troubleshooting. Minor drawbacks include the need for manual cleanup of injected code and the lack of server-level task automation. However, the overwhelming positive feedback highlights its effectiveness and ease of use. With a 60-day money-back guarantee, there's no reason not to give it a try—this tool is a must-have for anyone looking to streamline their WordPress management!

### FAQ (first 6)
- **What is Smart MCP?** Smart MCP is a WordPress plugin that turns your site into an AI workspace. It combines a native AI chat assistant with 64 WordPress tools (120 with Smart MCP Pro), a permission-based approval system, and a built-in MCP server that external AI clients can connect to.
- **Which AI clients can connect?** Claude Desktop, Claude Code, Claude.ai, ChatGPT, Codex, Codex CLI, Cursor, VS Code, GitHub Copilot, Antigravity, Windsurf, Cline, Roo, Kilo Code, and more.
- **Do I need my own AI provider API key?** Yes. Smart MCP connects to your own AI provider account, such as OpenAI, Anthropic, Gemini, or OpenRouter. You must provide your own API key, and AI usage costs are billed separately by your chosen provider.
- **Which AI providers are supported?** OpenAI, Anthropic, Google Gemini, OpenRouter, Ollama for local models, and any custom OpenAI-compatible endpoint.
- **Is it safe? What about permissions?** Every tool requires a WordPress capability, and medium or high-risk actions pause for your approval before running. Every AI turn and tool call is logged in an audit log with filters and CSV export.
- **Does it work with Elementor and WooCommerce?** Yes. Smart MCP has dedicated tools for Elementor pages, templates, sections, columns and native widgets, plus WooCommerce products, orders, customers, coupons, reviews and reports.

### Top Q&A
- 2026-12-03 **Can I upload files?** Can I upload files to the site using, for example, Telegram? For example: Is it possible to insert the desired images into the text and thumbnail via Telegram?
  - founder: Hi JuriyJ, thanks for asking! Right now the Telegram bot reads text messages only, so a photo you send it as an attachment is not used. What works from Telegram today: - Send a link to an image. The AI uploads it to your media library and can set it as the featured image (thumbnail) or put it inside the post text. - Ask for a photo without a link, 
- 2026-12-01 **can this work with gutenberg?** also can we send changes via claude and then it can connect to your tool to make the changes corect?
  - founder: Hi Wonka, thanks for asking! Yes to both. Gutenberg: Smart MCP works with the block editor. The AI reads and edits blocks, uses patterns, and on block themes updates templates and template parts in the Site Editor. It can change just one heading, paragraph or section and leave the rest of the page exactly as it was. Every change keeps a WordPress r
- 2026-12-03 **Every page meta stored** Someone noted this: It stores an undo copy in the post meta of every page it edits (up to ~2 MB each). Can it increase, how does one clear it if it gets too big? Can you clarify what this means to the load and does it have any affect on load? Also is
  - founder: Hi, thanks for the questions! That note describes older versions. Since version 1.0.9 of the free Smart MCP plugin (now on WordPress.org at 1.1.3), the undo copy is no longer stored in post meta, and older copies are moved out of post meta automatically. What is stored: Smart MCP only saves something when the AI changes a page. It saves the old val
- 2026-11-29 **I checked the plugin, I have a use case question** Security Clarification. Sample use case: if you ask it to "check my order count" and it instead (by mistake, bad instruction, or a compromised/hijacked session) runs something destructive, is this plugin designed to stop that, or is the only gate the
  - founder: Hi, good question. Yes, there is a safety net beyond the admin check, and you decide how strict it is. For your example: the order count comes from a read-only report tool. It has no code that can change anything, so asking for an order count cannot turn into a write through that tool. If the AI calls a different tool instead, these layers apply: -
- 2026-11-28 **Smart MCP compatibility with Nexter Tier 2 LTD, Nexter Abilities MCP and Telegram integration** Hi Team, I already own Nexter Tier 2 LTD and am interested in purchasing Smart MCP for our business website. Kindly clarify: 1. Can both plugins coexist on the same WordPress installation without conflicts? 2. Can both MCP servers connect simultaneou
  - founder: Hi Venkatesh, thanks for checking before you buy! Here are the answers: 1. Yes. Smart MCP runs its own MCP server on its own endpoint and doesn't bundle the shared MCP Adapter library. It's built to run alongside other MCP plugins, including Nexter's, without conflicts. 2. Yes. Most AI assistants (Claude, ChatGPT, Cursor, VS Code and others) let yo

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
| Price/budget fit | 10 | 2 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py smart-mcp` then `python3 qa_scan.py smart-mcp`._
