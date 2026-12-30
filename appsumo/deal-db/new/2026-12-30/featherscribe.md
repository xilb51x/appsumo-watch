# Featherscribe  
https://appsumo.com/products/featherscribe/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-30T06:31:57-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Featherscribe at $39.0 (Plus price on listing: $35.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 1
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2025-05-01; dates {'start_date': '2026-12-29T21:25:28.350589-06:00', 'end_date': None, 'schema_end_date': '2027-12-30T05:00:50.023493-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Featherscribe** $39.0 (Lifetime Deal): Computers: 3; Unlimited minutes: Yes; Transcript editor: Yes; Subtitles (SRT, WebVTT): Yes; Slides and handouts: Yes; Speaker labels: Yes; AI notes, your own AI: Yes; Watch folders: Yes; PDF and Word export: Yes; About 100 languages: Yes; Windows and Linux: Yes; All future updates: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `ai-notetakers` -> capability pool `transcription_summaries` (capability-pools.md section 11)
- Owned tools in that pool (capabilities.csv): RecapioGPT [Med] Code-based x1; IKI.AI [Low] License Tier 2 x1; Laxis [Low] License Tier 1 x1; Meetgeek [Low] License Tier 1 x1; PodNotes [Low] Code-based x2 -> Starter Plan

### Auto-scores (0-5)
- API/webhook/MCP in tier: **0** - No API, webhook or MCP mentioned for this deal
- Real limits: **5** - 0/12 entry-tier items are No/0. Key: Computers: 3
- Vendor health: **0** - 0 reviews; founded 2025-05
- Price/budget fit: **3** - Entry $39 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Do my recordings go to your servers?** No. Featherscribe transcribes on your computer. The only call to us is the licence check (and, in the trial, the trial-minute count). Notes go only to the AI you choose, and a local model keeps everything on your computer.
- **Do I need an AI account or credits to transcribe?** No. Transcription uses a speech model Featherscribe downloads once. An AI is only needed for the optional notes, and a free model on your own computer works.
- **How long does an hour of audio take?** On a 2018 laptop processor: about 6 minutes on Fast, 26 on Balanced, 100 on Accurate. With that laptop's graphics card, Accurate took 29 minutes. The setup tests your computer and suggests a quality.
- **Does it work offline?** With a licence, yes: it checks in once a day when online and asks to go online only after 14 days without. The free trial needs the internet to count its 30 minutes.
- **What happens after the 30 trial minutes?** Everything you made stays: transcripts, slides, notes and exports. You need a licence to transcribe more. Text, PDF and Word files made in the trial carry one line saying so.
- **Which files can it open?** MP4, MOV, MKV, WebM, AVI, MP3, M4A, WAV, FLAC and OGG, which covers Zoom, Teams and Meet recordings and phone voice memos.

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
| Price/budget fit | 10 | 3 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py featherscribe` then `python3 qa_scan.py featherscribe`._
