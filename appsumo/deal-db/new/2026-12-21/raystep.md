# Raystep  
https://appsumo.com/products/raystep/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-21T06:32:05-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 2 Devices at $59.0 (Plus price on listing: $53.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-12-17; dates {'start_date': '2026-12-21T05:06:01.741096-06:00', 'end_date': None, 'schema_end_date': '2027-12-21T05:31:41.023566-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **2 Devices** $59.0 (Lifetime Deal): Devices: 2
- **5 Devices** $119.0 (Lifetime Deal): Devices: 5
- **10 Devices** $199.0 (Lifetime Deal): Devices: 10

### Pre-fill: overlap and gap
- AppSumo subcategory `workflow-automation` -> capability pool `automation_glue` (capability-pools.md section 20)
- Owned tools in that pool (capabilities.csv): Activepieces [Med] License Tier 3 x1; ZeroWork [Med (High once hosted)] License Tier 3 x1; Twidget.io [Med] Business Plan (Code-based x3 -> 3 Codes); Toone [unrated] Toone Pro lifetime; AnyOAuth [unrated] Agency lifetime (3 codes)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/mcp but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/1 entry-tier items are No/0. Key: Devices: 2
- Vendor health: **0** - 0 reviews; founded 2026-12
- Price/budget fit: **3** - Entry $59 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Does Raystep work on Mac and Windows?** Raystep runs on Apple silicon Macs with macOS 14 Sonoma or later. Intel Macs aren't supported. Windows is coming very soon.
- **Is AI usage included?** No. The deal covers the app and every future update. For the AI, use your own OpenAI key (Raystep picks GPT-6.2 Sol for screen tasks and OpenAI bills you directly), a ChatGPT or Claude plan through Codex CLI or Claude Code, another provider, or a local model. If you'd rather not manage keys, buy opt
- **Which apps can Raystep use?** Ordinary Mac apps that allow screen capture and control, such as Safari, Chrome, TextEdit, Preview, Calculator and VS Code. It works best where buttons and fields are labelled, and it can also click by position on web pages and canvases. Games, virtual desktops and protected video may not work. For 
- **What does Raystep see, and where does it go?** Only the window, app or display you choose, and you can exclude private apps. The shared view and your request go to the AI provider you picked, or to OpenAI and Google if you use Raystep credits. Your own provider keys stay in your Mac's Keychain.
- **How do I stop it?** Press Escape twice to stop a running task. Ending a call stops screen sharing and actions straight away. In Do it for me, Raystep also drops any step whose target moved before it acted.
- **Can I talk to it?** Yes. Start a live call with Gemini Live, Gemini Live Duplex or OpenAI's GPT-Realtime using your own Google or OpenAI key, or use Gemini Live on Raystep credits. You can also hold a shortcut to dictate a request, transcribed on your Mac with Parakeet, Whisper or Apple dictation.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 2 | |
| Real limits | 10 | 5 | |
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

_Next: read full Q&A with `python3 qa_fetch.py raystep` then `python3 qa_scan.py raystep`._
