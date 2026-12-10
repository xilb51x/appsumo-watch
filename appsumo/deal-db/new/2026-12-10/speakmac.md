# Speakmac  
https://appsumo.com/products/speakmac/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-10T12:53:24-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $29.0 (Plus price on listing: $26.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2025-11-01; dates {'start_date': '2026-12-10T11:12:41.244213-06:00', 'end_date': None, 'schema_end_date': '2027-12-10T11:53:24.287668-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $29.0 (Lifetime Deal): Mac activations: 2
- **2 Codes** $58.0 (Lifetime Deal): Mac activations: 4
- **3 Codes** $87.0 (Lifetime Deal): Mac activations: 6

### Pre-fill: overlap and gap
- AppSumo subcategory `voice-dictation` -> capability pool `transcription_summaries` (capability-pools.md section 11)
- Owned tools in that pool (capabilities.csv): RecapioGPT [Med] Code-based x1; IKI.AI [Low] License Tier 2 x1; Laxis [Low] License Tier 1 x1; Meetgeek [Low] License Tier 1 x1; PodNotes [Low] Code-based x2 -> Starter Plan

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/mcp but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/1 entry-tier items are No/0. Key: Mac activations: 2
- Vendor health: **0** - 0 reviews; founded 2025-11
- Price/budget fit: **4** - Entry $29 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Is my voice data private?** Yes. Speakmac processes voice recordings locally on your Mac. Your audio never leaves your machine.
- **Can I record meetings?** Yes. Meeting recording (beta) captures your microphone and the meeting audio locally, without a bot joining the call. You can search, replay, and copy the transcript. It requires macOS 15 or later; five trial recordings are included before a paid license is required.
- **Is this a subscription?** No. Pay once and the app is yours forever. Your purchase includes 12 months of updates, and the version you have keeps working after that.
- **What if I want updates next year?** Your license includes 12 months of updates. After that the version you already have keeps working forever. You can optionally renew for another year of updates when you need it.
- **Do I need any API key?** No accounts or logins required. One-time setup, then it works forever.
- **Which Macs are supported?** Dictation supports Apple Silicon and Intel Macs running macOS 14 or later. Meeting recording (beta) requires macOS 15 or later.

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

_Next: read full Q&A with `python3 qa_fetch.py speakmac` then `python3 qa_scan.py speakmac`._
