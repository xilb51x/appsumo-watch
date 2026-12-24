# Slashspace  
https://appsumo.com/products/slashspace/

**Why in this batch:** end date 2027-01-09T05:59:59Z -> 2027-01-25T05:59:59Z  
**Fetched:** 2026-12-24T06:32:11-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Tier 1 at $69.0 (Plus price on listing: $62.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 4
- Rating: 4.93 from 28 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 2, '5': 26}; questions 68; buyers 271
- Vendor founded: 2024-06-15; dates {'start_date': '2026-11-17T12:00:05-06:00', 'end_date': '2027-01-24T23:59:59-06:00', 'schema_end_date': None, 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Tier 1** $69.0 (Lifetime Deal): Devices: 1; Local canvases: 100; Synced canvases: 0; Cloud storage: 0 GB; Team seats (soon): 0; Use Your ChatGPT / Claude Subscription: Either One; Bring your own key: No; Connectors / MCP: 5; Image generation: No; Video generation (soon): No
- **Tier 2** $149.0 (Lifetime Deal): Devices: 2; Local canvases: Unlimited; Synced canvases: 100; Cloud storage: 5 GB; Team seats (soon): 0; Use Your ChatGPT / Claude Subscription: ✓; Bring your own key: Yes; Connectors / MCP: Unlimited; Image generation: Yes; Video generation (soon): Yes
- **Tier 3** $199.0 (Lifetime Deal): Devices: 4; Local canvases: Unlimited; Synced canvases: 1000; Cloud storage: 10 GB; Team seats (soon): 0; Use Your ChatGPT / Claude Subscription: ✓; Bring your own key: Yes; Connectors / MCP: Unlimited; Image generation: Yes; Video generation (soon): Yes
- **Tier 4** $299.0 (Lifetime Deal): Devices: 10; Local canvases: Unlimited; Synced canvases: 10000; Cloud storage: 100 GB; Team seats (soon): 10; Use Your ChatGPT / Claude Subscription: ✓; Bring your own key: Yes; Connectors / MCP: Unlimited; Image generation: Yes; Video generation (soon): Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `ai-agents` -> capability pool `ai_chat_agents` (capability-pools.md section 21)
- Owned tools in that pool (capabilities.csv): Pickaxe [Med] License Tier 2 x1; NeuroBlock [High] Code-based x3 -> 3 Codes

### Auto-scores (0-5)
- API/webhook/MCP in tier: **5** - Entry tier lists: Connectors / MCP: 5
- Real limits: **3** - 6/10 entry-tier items are No/0. Key: Devices: 1; Local canvases: 100; Synced canvases: 0; Cloud storage: 0 GB
- Vendor health: **3** - 28 reviews, 4.93 avg; founded 2024-06
- Price/budget fit: **2** - Entry $69 vs ~$100 November discretionary (no business tool budget); refund 60 days

> AppSumo review summary: Slashspace is a canvas-first AI workspace designed to help visual thinkers and people with domain expertise work with AI as a partner. It brings sources and exploratory iterations together, making it easier to connect ideas and shape higher-quality work. First launched as Rabbitholes in 2024, it has evolved from a curiosity-led learning tool into a workbench for ambitious projects. The founders’ view is that interface design can help address problems such as AI slop, hallucinations, and fatigue.

### FAQ (first 6)
- **What is Slashspace?** Slashspace is an AI canvas for deep work where you run multiple connected AI conversations, files, and agents that share context, instead of juggling separate chat sessions and apps.
- **How does Slashspace work?** Slashspace is a desktop app like Claude or ChatGPT. With one major difference. Claude and others give you a list of chats as linear threads. Slashspace gives you canvases. You create a canvas scoped to one project / agenda. And within this canvas you can run many AI sessions with many AI models. You
- **Why not just use Claude Code, Cursor, or Codex?** Those tools are built around a single linear session and a single vendor. Slashspace gives you a spatial canvas, lets you switch models and providers mid-session, and keeps your work local-first so it stays yours. The great part about Slashspace is that it'll let you use your existing Claude or Chat
- **What AI models can I use?** Tier 1 lets you use one of your Claude / ChatGPT subscription, and all the local models. Tier 2 and above includes all AI models: any model from OpenAI, Anthropic, Google, Perplexity, xAI, or OpenRouter, plus local models through Ollama. You can also bring your own API keys (BYOK), and bring your su
- **Where is my data stored?** Slashspace is local-first: each canvas is a real folder on your computer holding its conversations and files. Tier 2 and Tier 3 also include synced canvases stored in the cloud so you can work across devices.
- **What is the difference between local and synced canvases?** Local canvases are saved on your device and are unlimited in every tier. Synced canvases are stored in the cloud and synced between devices: 100 in Tier 2, 1,000 in Tier 3, and 10,000 Tier 4

### Top Q&A
- 2026-12-18 **Video and Image Generation** I'm looking into this platform. It's an API marketplace for AI models that lets developers access text, image, video, music, and speech models through a single key and endpoint, with significantly lower prices per generation. This could be a great us
  - founder: Can you provide more details on what you mean? We have support for any OpenAI-compatible API endpoint on Slashspace. People already use OpenRouter on Slashspace, which acts as a single key to use many different models. Are you referring to something similar to that? If that is the case, we already have OpenRouter support.
- 2026-12-15 **Multiple Claude accounts in 1 workspace/multiple workspaces?** can i use multiple claude accounts to auto swap when limits for 1 run out and can multiple claude accounts be shared across multiple workspaces and auto swap when daily/weekly limits are reached?
  - founder: There are third party tools that let you do that. We don't do it ourselves. When you us claude on Slashspace, we a Claude Code terminal session behind the scenes and just act as an interface showing the inputs and the outputs. So if you can use a tool that autorotates accounts that'll be something Claude picks up. Slashspace just acts as the displa
- 2026-11-28 **Web Access** I would like to know why I don't have access to the Internet from the chat window (node)? Do I have to install/configure something additional to get Internet access for my selected LLM? I would like to write something like "Get me the 10 most importa
  - founder: Yes, you need to install a Tinyfish, Firecrawl, or Exa tool from the connectors tab.
- 2026-11-13 **how to connect local llm?** i cant see an option in the tool to connect local model from lm studio via server link so how do i do that?
  - founder: Go to Settings > Custom Providers > Add your baseURl and proceed
- 2026-11-20 **Any plans to support Gemini (Google AI Pro) and Kimi subscriptions, like you do with Claude Code and Codex?** Hi Praneeth! I pay for ChatGPT Plus, Claude Pro, Google AI Pro (Gemini) and Kimi. As I understand it, Slashspace uses Claude and ChatGPT subscriptions through the Claude Code and Codex CLIs, while Gemini and Kimi currently work only with API keys (Ti
  - founder: 1. yes we’re adding Antirgravity CLI 2. We can also add a Moonshot API. You can also add the api under custom providers

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 5 | |
| Real limits | 10 | 3 | |
| Vendor health | 10 | 3 | |
| Passive fit | 15 |  | |
| Bots that would use it | 5 |  | |
| Side-hustle angle | 5 |  | |
| Price/budget fit | 10 | 2 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py slashspace` then `python3 qa_scan.py slashspace`._
