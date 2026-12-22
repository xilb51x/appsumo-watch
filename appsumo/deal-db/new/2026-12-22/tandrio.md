# Tandrio  
https://appsumo.com/products/tandrio/

**Why in this batch:** RADAR (labs); price $49.0 -> $38.0; Plus price $44.1 -> $34.2; tiers [['1 Code', 49.0], ['2 Codes', 98.0], ['3 Codes', 147.0], ['4 Codes', 196.0], ['5 Codes', 245.0]] -> [['1 Code', 38.0], ['2 Codes', 76.0], ['3 Codes', 114.0], ['4 Codes', 152.0], ['5 Codes', 190.0]]  
**Fetched:** 2026-12-22T06:32:15-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $38.0 (Plus price on listing: $34.2)
- Refund window: 60 days; redeem within: 60 days; max stack: 5
- Rating: 5.00 from 1 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 1}; questions 3; buyers 15
- Vendor founded: 2026-10-21; dates {'start_date': '2026-11-23T22:56:58.403312-06:00', 'end_date': None, 'schema_end_date': '2027-12-22T05:32:15.161228-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $38.0 (Lifetime Deal): Workspaces: 1; Devices: 1; Flows: 5; MCP: No; Community Templates: No; Voice Dictation: No; Maestro assistant: No; MCP Maestro: No; Command-Line Version: No; Lifetime updates: Forever
- **2 Codes** $76.0 (Lifetime Deal): Workspaces: 2; Devices: 2; Flows: 10; MCP: Yes; Community Templates: Yes; Voice Dictation: Yes; Maestro assistant: No; MCP Maestro: No; Command-Line Version: No; Lifetime updates: Forever
- **3 Codes** $114.0 (Lifetime Deal): Workspaces: 6; Devices: 3; Flows: 30; MCP: Yes; Community Templates: Yes; Voice Dictation: Yes; Maestro assistant: Yes; MCP Maestro: Yes; Command-Line Version: No; Lifetime updates: Forever
- **4 Codes** $152.0 (Lifetime Deal): Workspaces: 12; Devices: 4; Flows: Unlimited; MCP: Yes; Community Templates: Yes; Voice Dictation: Yes; Maestro assistant: Yes; MCP Maestro: Yes; Command-Line Version: No; Lifetime updates: Forever
- **5 Codes** $190.0 (Lifetime Deal): Workspaces: Unlimited; Devices: 10; Flows: Unlimited; MCP: Yes; Community Templates: Yes; Voice Dictation: Yes; Maestro assistant: Yes; MCP Maestro: Yes; Command-Line Version: Yes; Lifetime updates: Forever

### Pre-fill: overlap and gap
- AppSumo subcategory `dev-utilities` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **1** - Entry tier says: MCP: No; MCP Maestro: No
- Real limits: **3** - 6/10 entry-tier items are No/0. Key: Workspaces: 1; Devices: 1; Flows: 5; MCP: No
- Vendor health: **0** - 1 reviews, 5.00 avg; founded 2026-10
- Price/budget fit: **3** - Entry $38 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Is Tandrio free?** The Free plan includes 1 workspace, 3 flows, and 1 device. AI providers bill model usage separately. AppSumo terms depend on the deal purchased: the original US$119 offer remains honored, while the current offer starts at US$49 per code. If you saw different terms, contact Tandrio support before pur
- **What do I need to get started?** A free Tandrio account (email or Google sign-in) and at least one agent CLI installed and signed in: Claude Code, Codex, Gemini CLI or OMP. Tandrio uses that CLI sign-in. A paid plan is optional.
- **Do agents touch my files?** Agents can read or modify files in the project folder, subject to your user permissions and each CLI’s rules. Use Git worktrees to isolate parallel work.
- **Where does my data go?** Workspaces, flows and history stay on your computer. Conversations with the models go straight from the CLI to the provider you chose.
- **Which systems are supported?** Windows 10 or later (x64), macOS on Apple Silicon and Linux x86_64 (Ubuntu 22.04 or newer). No installer is code-signed yet, so Windows SmartScreen and macOS Gatekeeper ask for one extra confirmation on first open.
- **Is the cost preview exact?** No. It is an estimate for comparing token costs by flow, agent, model, and reasoning level. Actual usage depends on your prompts, workflow, and provider. Tandrio includes no model credits or API usage; your provider handles billing.

### Top Q&A
- 2026-12-19 **Will this work with vexp?** Vexp or vepx, cant remember offhand saves credits by only sending the minimumum relevant info of code you are working on to reduce token cost without inhibiting production.
  - founder: Hi Solar! Yes, vexp.dev is the tool you’re thinking of. Tandrio already reduces repeated context between agents: it keeps handoffs concise, avoids passing along duplicate content, and trims repetitive test output. In Edit and Test mode, it also uses a local index to prioritize relevant files. vexp tackles a different part of the problem: it uses a 
- 2026-12-09 **System requirements, parallel agents, encryption, MCP integration and deployment capabilities?** Hi Felipe, I’m considering Tandrio for commercial SaaS and full\-stack web application development. Could you clarify: 1. What are the minimum and recommended CPU, GPU and RAM requirements? 2. How much RAM and CPU does Tandrio consume when idle and w
  - founder: Hi Marcus, Thanks for considering Tandrio — happy to clarify. 1. Requirements Tandrio is a native desktop app (macOS, Windows, Linux) built on Tauri/Rust. No GPU is required: it orchestrates cloud AI CLIs (Codex, Claude Code, Gemini, Copilot) — it does not run local models, so the heavy compute happens on the providers' side, not your machine. Any 
- 2026-12-01 **remote access** how to handle remote access, do you have app?
  - founder: Hi lairdminty! You can access Tandrio remotely from your phone’s browser. There’s no separate mobile app to install. On the computer running Tandrio, open Remote access and keep Tandrio running. On your phone, sign in to the same Tandrio account, then scan the pairing QR code or open the full pairing link. If both devices use Tailscale, you can cho

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 1 | |
| Real limits | 10 | 3 | |
| Vendor health | 10 | 0 | |
| Passive fit | 15 |  | |
| Bots that would use it | 5 |  | |
| Side-hustle angle | 5 |  | |
| Price/budget fit | 10 | 3 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py tandrio` then `python3 qa_scan.py tandrio`._
