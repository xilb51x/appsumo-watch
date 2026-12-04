# VibeCode.surf  
https://appsumo.com/products/vibecodesurf/

**Why in this batch:** RADAR (labs); rating None -> 5  
**Fetched:** 2026-12-04T14:51:10-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $119.0 (Plus price on listing: $107.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 1
- Rating: 5.00 from 1 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 1}; questions 8; buyers 15
- Vendor founded: 2026-10-01; dates {'start_date': '2026-11-23T22:53:11.200337-06:00', 'end_date': None, 'schema_end_date': '2027-12-04T13:51:10.231959-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $119.0 (Lifetime Deal): Future updates: Yes; Every model provider: Yes; Compare mode: Yes; Projects and agents: unlimited; Bring your API Key's: Yes; Computers you can use: 1; MacOS, Windows and Linux: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `dev-utilities` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **5** - Entry tier lists: Bring your API Key's: Yes
- Real limits: **5** - 0/7 entry-tier items are No/0. Key: Projects and agents: unlimited; Computers you can use: 1
- Vendor health: **0** - 1 reviews, 5.00 avg; founded 2026-10
- Price/budget fit: **0** - Entry $119 vs ~$100 November discretionary (no business tool budget); refund 60 days — over budget

### FAQ (first 6)
- **Do I need my own API key?** Yes. You connect a model provider you already use, or a local model through Ollama or LM Studio, and you pay that provider directly for what the agents use.
- **Is this really lifetime access?** Yes. You pay once and keep the whole app on your computer for good, with every future update.
- **What does one code give me, and what does stacking add?** One code is the full app on one computer. Each extra code adds one more computer, up to five.
- **Which computers does it run on?** macOS, Windows and Linux. The Mac version has had the most testing so far.
- **Can I move my licence to a new computer?** Yes. Sign out on the old computer, or remove it in your account, and sign in on the new one.
- **Does my code leave my computer?** No. Your code, chats and API keys stay on your machine, and requests go straight from the app to the model provider you chose.

### Top Q&A
- 2026-12-04 **Smart fix code and deep code analysis** Can you add agent to do auto correct or fix error code? Also also add deep code analysis to the platform then notify what to build next?
  - founder: Good news, most of this is already in the app. Fixing errors: when a command fails in the terminal, a "Fix with agent" button appears and sends the error to an agent, which reads it, changes the code and runs it again. Agents also run your app and open it in a real browser to check their own work, and they fix what they find before they report back
- 2026-12-02 **additions** can you add mistral vibe harness like codex, and also Devin ai harness?
  - founder: Hi lairdminty, Thanks for the suggestion. Both make sense next to Codex CLI and Claude Code. Mistral Vibe is a good fit. Its command-line program can run a task and report each step as it works, which is what the app needs to show replies, commands and file changes in the chat. I am adding it to the list for an upcoming update. Devin is harder toda
- 2026-12-01 **Error while executing application** I am doing on trial run and trying to create a simple landing page, but getting error as: Provider error 400: [{ "error": { "code": 400, "message": "Function call is missing a thought_signature in functionCall parts. This is required for tools to wor
  - founder: Hi AnuNags, Thanks for reporting this, and sorry it stopped your test. This was a bug on our side, not something you did wrong. It happened with the newest Gemini models when they are connected through the Google Gemini provider: the app was leaving out a piece of information Google requires on every step after the first. It is fixed in version 0.1
- 2026-11-29 **MCP on Vibecode.Surf** do MCP ready in Vibecode.Surf? can connect with https://vexp.dev/ for token saving?
  - founder: Hi, Yes, MCP is in VibeCode.surf since version 0.1.6. You add servers in Settings under "MCP servers", either as a command that runs on your computer or as an address, and agents can then use their tools next to the built-in ones. You can also paste the same "mcpServers" block you use in Cursor or Claude Desktop. About vexp: it is an MCP server tha
- 2026-11-29 **q** I attempted to install VibeCode.surf on Windows 11 Pro today, November 29, 2026. Microsoft Defender detected the installed app.exe as Trojan:Win32/Bearfoos.A!ml, classified it as severe, and successfully quarantined and removed it. Defender also conf
  - founder: Hi, an update on the Windows detection you reported. What is done, in version 0.1.10: - Every download now has an official SHA-256 checksum, shown on your account page next to the download. - The installed program is now vibecode-surf.exe. It used to be app.exe, a generic name that did not help. Windows 0.1.10 installer, VibeCode.surf_0.1.10_x64-se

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
| Price/budget fit | 10 | 0 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py vibecodesurf` then `python3 qa_scan.py vibecodesurf`._
