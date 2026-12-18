# Tora  
https://appsumo.com/products/tora/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-18T06:32:06-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 code at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-09-25; dates {'start_date': '2026-12-18T03:48:24.900808-06:00', 'end_date': None, 'schema_end_date': '2027-12-18T05:32:05.915094-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 code** $49.0 (Lifetime Deal): Macs with Pro: 1; Cloud meeting hours: 10; Cloud dictation hours: 5; Cloud tokens: 2M
- **2 codes** $98.0 (Lifetime Deal): Macs with Pro: 2; Cloud meeting hours: 20; Cloud dictation hours: 10; Cloud tokens: 4M
- **3 codes** $147.0 (Lifetime Deal): Macs with Pro: 3; Cloud meeting hours: 30; Cloud dictation hours: 15; Cloud tokens: 6M

### Pre-fill: overlap and gap
- AppSumo subcategory `voice-dictation` -> capability pool `transcription_summaries` (capability-pools.md section 11)
- Owned tools in that pool (capabilities.csv): RecapioGPT [Med] Code-based x1; IKI.AI [Low] License Tier 2 x1; Laxis [Low] License Tier 1 x1; Meetgeek [Low] License Tier 1 x1; PodNotes [Low] Code-based x2 -> Starter Plan

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions mcp but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/4 entry-tier items are No/0. Key: Macs with Pro: 1; Cloud meeting hours: 10; Cloud dictation hours: 5; Cloud tokens: 2M
- Vendor health: **0** - 0 reviews; founded 2026-09
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Is it really unlimited?** Yes. On your Mac, Tora has no monthly limit on dictated words, meetings or minutes, and all four agents run there with no account, no trial and no card. Each recording stops at 2 hours by default, and you can raise that to 3 hours in Settings.
- **What does a code add?** Tora Pro for life on one Mac: AI answers and chat across all your meetings, "What did I miss?" during calls, and notes sent to Notion, Slack, Linear or Gmail, with the models on your Mac. On top, a one-time Cloud pack: 10 hours of meetings, 5 hours of dictation and 2 million tokens on Tora Cloud's l
- **What happens when the Cloud credits run out?** Tora Pro and all four agents keep working with the models on your Mac, with no limits. Only the larger Tora Cloud models stop, until you add Tora Cloud.
- **Is this a lifetime deal?** Yes. Tora Pro stays on for life on your Mac, with every future update to it, and your Cloud credits never expire. The Cloud pack is used once and does not refill.
- **Can I stack codes?** Yes, up to 3 codes on one Tora account. Each code adds Pro and a Cloud pack on one more Mac.
- **Which Macs does Tora run on?** A Mac with Apple silicon (M1 or later) and macOS 26 or later. Macs without a notch show the same island at the top centre of the screen. Tora does not run on Windows, iPhone or Intel Macs.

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

_Next: read full Q&A with `python3 qa_fetch.py tora` then `python3 qa_scan.py tora`._
