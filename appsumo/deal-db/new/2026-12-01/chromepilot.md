# ChromePilot  
https://appsumo.com/products/chromepilot/

**Why in this batch:** RADAR (labs); rating None -> 5  
**Fetched:** 2026-12-01T07:48:16-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $19.0 (Plus price on listing: $17.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 1
- Rating: 5.00 from 1 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 1}; questions 4; buyers 17
- Vendor founded: 2025-05-25; dates {'start_date': '2026-11-23T04:58:47.001197-06:00', 'end_date': None, 'schema_end_date': '2027-12-01T06:37:23.210666-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $19.0 (Lifetime Deal): Lifetime access: Pro Plan; All future updates: ✓Included; Autonomous AI Web Agent: Computer Use; Auto form-filler: Instant; Text-to-speech reader: 30+ voices; Voice typing keyboard: Any web input; Voice & Vision assistant: Gemini Live; Chat with PDFs & docs: With citations; Chat with open tabs: Yes; Google Sheets sync: Real-time; Gmail & Calendar sync: Yes; SQL database queries: Read-only; Webhook automation: n8n, Zapier, Make; Interactive AI charts: Inline

### Pre-fill: overlap and gap
- AppSumo subcategory `no-code-automation` -> capability pool `automation_glue` (capability-pools.md section 20)
- Owned tools in that pool (capabilities.csv): Activepieces [Med] License Tier 3 x1

### Auto-scores (0-5)
- API/webhook/MCP in tier: **5** - Entry tier lists: Webhook automation: n8n, Zapier, Make
- Real limits: **5** - 0/17 entry-tier items are No/0. Key: Lifetime access: Pro Plan; All future updates: ✓Included; Autonomous AI Web Agent: Computer Use; Auto form-filler: Instant
- Vendor health: **0** - 1 reviews, 5.00 avg; founded 2025-05
- Price/budget fit: **4** - Entry $19 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What is an AI browser extension?** An AI browser extension like ChromePilot adds an AI assistant directly to your browser. It can read and summarize pages, answer questions, automate multi-step tasks, and take actions on websites using plain-English commands, without leaving the tab you are on.
- **Which browsers does ChromePilot work on?** ChromePilot works on all Chromium-based browsers, including Chrome, Edge, Brave, and Arc, so you get the same AI assistant regardless of which one you use.
- **How does the BYOK (Bring Your Own Key) model work? Does it cost extra?** With BYOK, you connect your personal Google Gemini API key directly in the extension settings (we include an easy 2-minute step-by-step setup guide). Google offers a very generous free tier for Gemini models, and even on paid pay-as-you-go tiers, it costs fractions of a penny for thousands of querie
- **Can an AI extension automate tasks and fill out forms on websites?** Yes. ChromePilot can navigate websites, click, scroll, and fill forms to complete multi-step tasks from a single instruction. It reads each field on the page and can fill forms, including job applications, from your saved details or an uploaded resume.
- **Can ChromePilot work on pages I'm logged into or behind a paywall?** Yes. Because ChromePilot reads the content already loaded in your browser, it can summarize and answer questions about pages you are logged into or that sit behind a paywall, using your existing session.
- **Can ChromePilot connect to apps like Gmail, GitHub, and Google Sheets?** Yes. ChromePilot connects to tools like Gmail, Google Calendar, Google Sheets, GitHub, and databases, so it can send emails, manage events, update spreadsheets, and act on your repositories directly from chat.

### Top Q&A
- 2026-11-30 **External MCP Control and Bidirectional n8n Integration** Can ChromePilot operate as an MCP server, allowing external AI agents such as Paperclip, Claude or a self-hosted n8n instance to initiate browser automation tasks and retrieve their results? Or does it only operate as an MCP client? Can an incoming w
  - founder: 1. MCP Server vs. MCP Client (External Orchestration) Currently, **ChromePilot operates exclusively as an MCP client**, not an MCP server. This means ChromePilot can connect outbound to remote MCP servers/tools to extend its own capabilities, but it does not currently expose an incoming MCP server endpoint or local API for external agents (like Cla
- 2026-11-26 **Does it use oneshort or recursive rethinking promt** I want to automate video creation and audio creation I already have software I currently use chatgpt sol with limitations can this replace with this tool?
  - founder: Hi there! To answer your questions: * **Prompting approach:** ChromePilot doesn't rely on rigid, single-shot templates. It uses a dynamic, step-by-step reasoning and tool-execution loop that adapts based on live page states, data retrieved, and multi-step plans (such as combining browser automation, form filling, and tool connectors). * **Video & A
- 2026-11-25 **Gemini** Can you add functionality to use gemini subscription as well
  - founder: I desperately want to do this, but gemini dosent allow to user there own subscription. Only OpenAI has this type of functionality.
- 2026-11-23 **Does it only work with the Google Gemini API?** Does it only work with the Google Gemini API? I am curious to know if this functionality is limited exclusively to that specific API or if it can also be integrated with other platforms. Understanding the scope of compatibility would help in determin
  - founder: Yes Chromepilot works only on Gemini API, the reason behind that is gemini has multi models It can generate text, video, Images, audio also it has CUA api for autobrowsing Live Api for live voice & vision assistant. embedding api for documents chunking etc. no other platforms supports this much features. If I had integrated other API supports most 

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 5 | |
| Real limits | 10 | 5 | |
| Vendor health | 10 | 0 | |
| Passive fit | 15 |  | |
| Bots that would use it | 5 |  | |
| Side-hustle angle | 5 |  | |
| Price/budget fit | 10 | 4 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py chromepilot` then `python3 qa_scan.py chromepilot`._
