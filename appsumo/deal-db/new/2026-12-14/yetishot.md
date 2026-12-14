# YetiShot  
https://appsumo.com/products/yetishot/

**Why in this batch:** RADAR (labs); price $2.0 -> $5.0; Plus price $1.8 -> $4.5; tiers [['1 Code', 2.0]] -> [['1 Code', 5.0]]  
**Fetched:** 2026-12-14T06:31:45-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $5.0 (Plus price on listing: $4.5)
- Refund window: 60 days; redeem within: 60 days; max stack: 1
- Rating: 5.00 from 1 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 1}; questions 1; buyers 3
- Vendor founded: 2026-11-16; dates {'start_date': '2026-11-23T01:55:40.822007-06:00', 'end_date': None, 'schema_end_date': '2027-12-14T05:31:44.661868-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $5.0 (Lifetime Deal): Use on all your Macs: Yes; No subscription: Yes; Offline after activation: Yes; In-app updates: Yes; Built-in markup editor: Yes; Window search and preview: Yes; Repeat last capture: Yes; Clipboard-only mode: Yes; PNG and JPEG export: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `dev-utilities` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **0** - No API, webhook or MCP mentioned for this deal
- Real limits: **5** - 0/9 entry-tier items are No/0. Key: Use on all your Macs: Yes; No subscription: Yes; Offline after activation: Yes; In-app updates: Yes
- Vendor health: **0** - 1 reviews, 5.00 avg; founded 2026-11
- Price/budget fit: **4** - Entry $5 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **How is YetiShot different from the built-in Mac screenshot tool?** You can capture a covered window without bringing it forward. Press Control + Option + W, type part of its title, preview with Command + Y and press Return to copy. Control + Option + R captures it again. See all shortcuts at yetishot.com/docs.
- **Does YetiShot work with Claude, Codex and Cursor?** Yes, wherever the chat accepts pasted images. YetiShot copies the screenshot to your Mac clipboard. You decide what to paste and when to send it. There’s no AI account to connect.
- **Which Macs are supported?** You need a Mac with Apple silicon (M1 or newer) running macOS 14 Sonoma or later. YetiShot doesn’t run on Intel Macs or Windows PCs.
- **Why does YetiShot ask for Screen Recording permission?** macOS requires it to list and capture windows. YetiShot processes screenshots locally. You can use Mark Up Image to edit an existing PNG, JPEG, HEIC, TIFF or WebP image without screen access. The original file stays unchanged.
- **Can I hide sensitive details without saving a new file?** Use Cover to hide text with a solid block and check the result before sharing. Blur can leave text readable. In Settings → Output, choose Clipboard only to skip saving a new file. Any earlier file stays on disk and may still show the original details.
- **What does one AppSumo code include?** One code gives you lifetime access to YetiShot on your Macs and all future plan updates. You can work offline after activation. There’s no subscription, and codes don’t stack.

### Top Q&A
- 2026-12-07 **questions** 1. can we not crop a screen shot with this tool and only the whole screen? 2. can we edit screenshots add on backgrounds or highlight something in the screenshot?
  - founder: Hi Wonka, thanks for asking! 1. You can capture the whole screen, a single window, or just the area you need. If you want to crop a window screenshot, hold **Command** and click the window in YetiShot’s list. That opens the editor, where you can choose **Crop**. 2. You can highlight part of a screenshot, draw an arrow, or add text and numbered mark

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 0 | |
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

_Next: read full Q&A with `python3 qa_fetch.py yetishot` then `python3 qa_scan.py yetishot`._
