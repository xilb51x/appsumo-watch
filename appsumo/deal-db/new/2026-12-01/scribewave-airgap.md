# Scribewave Airgap  
https://appsumo.com/products/scribewave-airgap/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-01T07:48:30-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 1
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 2
- Vendor founded: 2023-12-23; dates {'start_date': '2026-11-30T19:23:23.211740-06:00', 'end_date': None, 'schema_end_date': '2027-12-01T06:11:31.691892-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $49.0 (Lifetime Deal): Unlimited transcription: Yes; Lifetime updates: Yes; All features: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `voice-dictation` -> capability pool `transcription_summaries` (capability-pools.md section 11)
- Owned tools in that pool (capabilities.csv): RecapioGPT [Med] Code-based x1; IKI.AI [Low] License Tier 2 x1; Laxis [Low] License Tier 1 x1; Meetgeek [Low] License Tier 1 x1; PodNotes [Low] Code-based x2 -> Starter Plan

### Auto-scores (0-5)
- API/webhook/MCP in tier: **0** - No API, webhook or MCP mentioned for this deal
- Real limits: **5** - 0/3 entry-tier items are No/0. Key: Unlimited transcription: Yes; Lifetime updates: Yes; All features: Yes
- Vendor health: **1** - 0 reviews; founded 2023-12
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Does my audio ever leave my computer?** No. Airgap transcribes audio, labels speakers, redacts names, searches your library, and runs its built-in AI directly on your computer. It only connects online to activate your licence, download speech models once, and optionally check for updates. If you connect a cloud AI provider with your own k
- **Does it work offline?** Yes, once setup finishes. You need an internet connection to activate your licence and download the speech models. After that, you can record, transcribe, edit, search, and export completely offline.
- **Which computers does it run on?** macOS 13 or newer on Apple Silicon, and Windows 10 or 11 (x64). Airgap does not support Intel Macs or Linux. Computers with 8 GB of RAM or more run the most accurate speech models.
- **How accurate is it?** Accuracy depends on your audio quality, language, and hardware, so Scribewave publishes test scores for each language, including the weaker ones. For difficult recordings, Scribewave online is more accurate, so you can upload just that file when privacy allows.
- **Can it transcribe meetings without a bot?** Yes. Airgap records your microphone and the call audio locally, so no bot joins your Zoom, Meet, or Teams call.
- **Can my organisation buy it?** Yes, through an annual site licence from €3,000 a year with no per-user or per-hour fees, including invoice billing and an evaluation pack for security review.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 0 | |
| Real limits | 10 | 5 | |
| Vendor health | 10 | 1 | |
| Passive fit | 15 |  | |
| Bots that would use it | 5 |  | |
| Side-hustle angle | 5 |  | |
| Price/budget fit | 10 | 3 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py scribewave-airgap` then `python3 qa_scan.py scribewave-airgap`._
