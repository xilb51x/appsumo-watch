# Contral  
https://appsumo.com/products/contral/

**Why in this batch:** end date 2026-12-14T05:59:59Z -> 2026-12-17T05:59:59Z  
**Fetched:** 2026-12-14T06:31:33-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Tier 1 (Pro) at $79.0 (Plus price on listing: $71.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: 3.50 from 2 reviews; distribution {'1': 0, '2': 0, '3': 1, '4': 1, '5': 0}; questions 10; buyers 18
- Vendor founded: 2026-03-21; dates {'start_date': '2026-12-14T00:00:00-06:00', 'end_date': '2026-12-16T23:59:59-06:00', 'schema_end_date': None, 'timer_reason': {'reason': 'Plus access ending', 'messaging': {'extra_large': 'Plus access ends in', 'large': 'Plus access ends in', 'medium': 'Plus access ends in', 'small': 'Plus access ends in', 'info_tip': "Plus members, this is your last chance to grab this exclusive deal before it's gone!"}, 'sale_ends_at': None}, 'timer_end_date': None}; ending soon: True
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Tier 1 (Pro)** $79.0 (Lifetime Deal): AI messages: 500 per day; Deep dives: 10 per day; Codebase analyses: 5 per month; Extension web searches: 500 per month; Sessions: 50; Completion certificates: No; Premium model access: No; Priority inference speed: No
- **Tier 2 (Pro)** $139.0 (Lifetime Deal): AI messages: 1,000 per day; Deep dives: 20 per day; Codebase analyses: 10 per month; Extension web searches: 1,500 per month; Sessions: 100; Completion certificates: No; Premium model access: No; Priority inference speed: No
- **Tier 3 (Pro+)** $299.0 (Lifetime Deal): AI messages: Unlimited per day; Deep dives: 200 per day; Codebase analyses: 100 per month; Extension web searches: 7,500 per month; Sessions: 200; Completion certificates: Yes; Premium model access: Yes; Priority inference speed: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `dev-utilities` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)
- Previously scored theme: dev (AI coding tutor)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api but the entry-tier list does not confirm it (unverified)
- Real limits: **3** - 3/8 entry-tier items are No/0. Key: AI messages: 500 per day; Deep dives: 10 per day; Codebase analyses: 5 per month; Extension web searches: 500 per month
- Vendor health: **0** - 2 reviews, 3.50 avg; founded 2026-03
- Price/budget fit: **2** - Entry $79 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What is Contral?** Contral is an AI IDE with a built-in teaching layer. A repo-aware agent writes code while explaining every line, pattern, and decision in real time, and Defense Mode requires you to prove you understood the code before it ships.
- **How is Contral different from Cursor or Copilot?** Cursor and Copilot write code for you but don't teach anything. Contral adds explanations, learning paths, deep dives, and Defense Mode on top of a repo-aware coding agent.
- **What is BYOK?** Bring your own key lets you use API keys from providers like OpenAI, Anthropic, or Google. Every AppSumo tier includes unlimited BYOK messages.
- **How do extension web search limits work?** The VS Code style extension gets 500 searches a month on tier 1, 1,500 on tier 2, and 7,500 on tier 3. These limits apply only to extension web search, not the standalone Contral IDE.
- **How does Defense Mode work?** After the AI agent writes code, Defense Mode highlights key functions and decisions and asks targeted questions. You explain the code in your own words, get feedback, and the code is only accepted into your project once you demonstrate understanding.
- **Who should use Contral instead of Cursor?** Developers who vibecode but want to understand what they are shipping, learners who want a real IDE rather than a browser sandbox, and anyone tired of copying AI generated code without knowing how it works.

### Top Q&A
- 2026-10-29 **Queries** Hi, Which code bases it will work with? For example Python (which version), Java script, Linux, R ?So if I use natural language instructions, can it. Uild web applications, mobile apps and help in creating AI agents which I can connect to LLM? What i
  - founder: Hi! Build mode works with any language, including Python, JavaScript and R. Learn Mode teaches Java for now, with more languages coming. Hosted models are included (Nemotron 3 Super and gpt-oss-20b), and bringing your own key is optional and unlimited. Unlike using Claude directly, Contral teaches you while it builds, so you actually learn. More is
- 2026-11-27 **About Premium model** I want to know Which Premium models include in Tier 3? GLM, DeepSeek? thanks
  - founder: Hi, thanks for asking! Premium model access on Tier 3 covers Contral's hosted models, which are open-source (open-weight) models served through NVIDIA. Right now that's NVIDIA Nemotron as the default reasoning model, plus options in the model picker like DeepSeek V3.2, Qwen 2.5 Coder and GPT-OSS 120B. Tier 3 also gets priority inference speed. GLM 
- 2026-10-18 **Contral's Build mode feature** Per read thru the Q&A may i confirm Contral's Build mode can build the App? If Yes, what is the credit usage and credit limit per Tier?
  - founder: Hi naturepharma.me, thanks for reading through the Q&A! Yes, Contral's Build mode can build an app from scratch. Open an empty folder, describe what you want, and it creates the files, writes the code, and can run install and dev-server commands with your approval. Bigger apps may take a few messages. Usage is tracked per feature rather than as one
- 2026-10-21 **build mobile app** Can Contral build mobile App with it own agent? what is the model support for local llm ?
  - founder: Hi! Yes, Build mode's agent can write React Native, Flutter or native mobile code; there's no mobile starter template, so you run it on your own emulator/device. Local LLMs work via BYOK: Ollama is built into the extension (http://localhost:11434/v1, any model), and LM Studio/vLLM or any OpenAI-compatible server work via a custom base URL. BYOK mes
- 2026-10-15 **Contral.ai vs condemate.ai** Apart from the teaching feature, how much Contral.ai is different from codemate.ai app?
  - founder: Hi cikandar, thanks for asking! Beyond the teaching layer, here's how Contral is set up today: Build mode is a repo-aware coding agent with Plan, Fast, Deep, and Recursive modes. Plan starts read-only and ends in a plan you approve or reject; Recursive can draft, critique, and revise its own output. Contral never writes files silently. Edits show u

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 2 | |
| Real limits | 10 | 3 | |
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

_Next: read full Q&A with `python3 qa_fetch.py contral` then `python3 qa_scan.py contral`._
