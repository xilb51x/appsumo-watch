# TranscribeText  
https://appsumo.com/products/transcribetext/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-17T06:31:52-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $39.0 (Plus price on listing: $35.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2025-06-25; dates {'start_date': '2026-12-16T20:47:59.200056-06:00', 'end_date': None, 'schema_end_date': '2027-12-17T05:31:51.500363-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $39.0 (Lifetime Deal): Monthly transcription: 25 hours; Max length per file: 10 hours; Max size per file: 6 GB; Files per batch upload: 20 files
- **2 Codes** $78.0 (Lifetime Deal): Monthly transcription: 60 hours; Max length per file: 10 hours; Max size per file: 6 GB; Files per batch upload: 20 files
- **3 Codes** $117.0 (Lifetime Deal): Monthly transcription: 120 hours; Max length per file: 10 hours; Max size per file: 6 GB; Files per batch upload: 20 files

### Pre-fill: overlap and gap
- AppSumo subcategory `voice-dictation` -> capability pool `transcription_summaries` (capability-pools.md section 11)
- Owned tools in that pool (capabilities.csv): RecapioGPT [Med] Code-based x1; IKI.AI [Low] License Tier 2 x1; Laxis [Low] License Tier 1 x1; Meetgeek [Low] License Tier 1 x1; PodNotes [Low] Code-based x2 -> Starter Plan

### Auto-scores (0-5)
- API/webhook/MCP in tier: **0** - No API, webhook or MCP mentioned for this deal
- Real limits: **5** - 0/4 entry-tier items are No/0. Key: Monthly transcription: 25 hours; Max length per file: 10 hours; Max size per file: 6 GB; Files per batch upload: 20 files
- Vendor health: **0** - 0 reviews; founded 2025-06
- Price/budget fit: **3** - Entry $39 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What happens if I go over my monthly hours?** Your hours reset every month. If you regularly need more, stack another code (up to 3) to move up a tier: 25, 60 or 120 hours a month.
- **Can I edit transcripts in the app?** Not yet. Today you can export to DOCX and edit there. In-browser editing and speaker renaming are in progress on our public roadmap, and lifetime users get them automatically.
- **What audio and video formats can I transcribe?** MP3, WAV, M4A, FLAC, OGG, WEBM, MP4, MOV, AVI and other common formats, up to 10 hours and 6 GB per file. Video is handled automatically, so you don't need to extract the audio first.
- **How accurate is it?** We use Whisper large-v3, with long files split at natural pauses and lines hallucinated on silent audio filtered out. Clear audio with one person speaking at a time gives the best results, and you can try it free before you buy.
- **Which languages can I transcribe?** TranscribeText recognizes 100+ languages, including English, Spanish, French, German, Portuguese, Japanese, and Chinese, and can translate finished subtitles into another language.
- **Do you support VTT or other subtitle formats?** You can export TXT, DOCX, SRT subtitles, timed text and speaker-labeled versions today; SRT works on most platforms. VTT, CSV and JSON exports are on our public roadmap.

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

_Next: read full Q&A with `python3 qa_fetch.py transcribetext` then `python3 qa_scan.py transcribetext`._
