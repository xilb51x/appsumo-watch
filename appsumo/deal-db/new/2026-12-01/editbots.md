# EditBots  
https://appsumo.com/products/editbots/

**Why in this batch:** RADAR (labs); price $45.0 -> $20.0; Plus price $40.5 -> $18.0; tiers [['1 Code', 45.0]] -> [['1 Code', 20.0]]  
**Fetched:** 2026-12-01T07:48:18-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $20.0 (Plus price on listing: $18.0)
- Refund window: 60 days; redeem within: 60 days; max stack: 1
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-11-16; dates {'start_date': '2026-11-28T15:53:10.769967-06:00', 'end_date': None, 'schema_end_date': '2027-12-01T06:11:54.013174-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $20.0 (Lifetime Deal): Clean cut from retakes: Yes; Filler word removal: Yes; Silence cutting: Yes; Smart screen + cam layout: Yes; Different styles captions: Yes; Reels from one recording: Yes; Posting order suggestion: Yes; B-roll plate generation: Yes; Pre-export quality checks: Yes; Chapter generation: Yes; Voice cleanup: Yes; Music ducking: Yes; Unlimited videos: Yes; Color correction: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `video-editing` -> capability pool `video_gen` (capability-pools.md section 3)
- Owned tools in that pool (capabilities.csv): FlexClip [High] Code-based x2 -> Plan 2; Followr Studio [High] License Tier 3 x1; MagicFit [High] License Tier 4 x1; NinjaTools [High] License Tier 2 x2; QuickReel [High] License Tier 4 x1; Steve.AI [Med] License Tier 2 x1; Inksprout [Low] Code-based x1

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions make but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/22 entry-tier items are No/0. Key: Clean cut from retakes: Yes; Filler word removal: Yes; Silence cutting: Yes; Smart screen + cam layout: Yes
- Vendor health: **0** - 0 reviews; founded 2026-11
- Price/budget fit: **4** - Entry $20 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What do I need to run EditBots?** The Claude desktop app on Windows (macOS is in beta) and about 5 GB of free disk space. A Claude Pro plan is recommended since EditBots tells you upfront how much of your plan an edit will use. It also works in Claude Code.
- **Does my video get uploaded anywhere?** No. Cutting, rendering and transcription run on your computer. Claude sees the transcript text and a few still frames it needs to make decisions. Your footage never leaves your machine.
- **Do I need to know how to edit?** No. EditBots asks the questions an editor would ask, in plain words, and shows each answer as a short render on your own clip.
- **How do I get my licence key?** Enter your code and email at editbots.app/appsumo and your licence key appears on the page. Entering the same code and email again shows it again. It's the same lifetime key as a regular purchase: up to 3 computers, all updates included.
- **How does 'a week of reels' work?** After your long video is approved, EditBots recommends 5 to 7 reels that stand on their own, renders the ones you pick in 9:16, and suggests a posting order, strongest first.
- **Will it make my video look like AI slop?** It's built to do the opposite. Every effect needs a reason tied to what you're saying, there's a hard limit on how busy a video can get, and you approve every step.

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
| Price/budget fit | 10 | 4 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py editbots` then `python3 qa_scan.py editbots`._
