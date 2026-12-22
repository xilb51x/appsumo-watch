# Dictiq  
https://appsumo.com/products/dictiq/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-22T06:31:49-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 code at $4.0 (Plus price on listing: $3.6)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-07-20; dates {'start_date': '2026-12-21T14:31:31.603540-06:00', 'end_date': None, 'schema_end_date': '2027-12-22T05:11:04.376215-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 code** $4.0 (Lifetime Deal): for life: 1 licence
- **2 codes** $8.0 (Lifetime Deal): for life: 2 licences
- **3 codes** $12.0 (Lifetime Deal): for life: 3 licences

### Pre-fill: overlap and gap
- AppSumo subcategory `voice-dictation` -> capability pool `transcription_summaries` (capability-pools.md section 11)
- Owned tools in that pool (capabilities.csv): RecapioGPT [Med] Code-based x1; IKI.AI [Low] License Tier 2 x1; Laxis [Low] License Tier 1 x1; Meetgeek [Low] License Tier 1 x1; PodNotes [Low] Code-based x2 -> Starter Plan

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions make but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/1 entry-tier items are No/0. Key: for life: 1 licence
- Vendor health: **0** - 0 reviews; founded 2026-07
- Price/budget fit: **4** - Entry $4 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What does one code give me?** Dictation in Spanish, French, Arabic, Hindi and Urdu, Smart-fix cleanup and the use of your own AI endpoint, on the Windows and Mac downloads, for life. English dictation needs no code. You can stack up to 3 codes, and each extra code lets you give Dictiq to one more person, with a licence key made 
- **Does it include updates?** Yes, lifetime updates.
- **Where does it run?** Windows 11, 64-bit, and a Mac with Apple silicon on macOS 13 or later.
- **What does the browser app do?** Your speech becomes text on your device, then that text, never the audio, is sent to dictiq.app and on to Anthropic's AI service to correct it, and Dictiq does not keep it. This online correction is on when you start, and you can switch it off. The desktop app adds typing at the cursor, a hotkey, a 
- **Does my voice leave my computer?** What you dictate in the Windows and Mac apps stays on your machine unless you add your own AI endpoint. The network is used to download the models you choose, and the key from your code is checked on your computer.
- **Does a code cover the Android app?** No, the Android app is bought separately on Google Play. A code covers the Windows and Mac downloads from dictiq.app.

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

_Next: read full Q&A with `python3 qa_fetch.py dictiq` then `python3 qa_scan.py dictiq`._
