# BatchEdits  
https://appsumo.com/products/batchedits/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-10T12:10:34-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: License Tier 1 at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 3
- Vendor founded: 2025-08-01; dates {'start_date': '2026-11-26T00:00:13.681220-06:00', 'end_date': None, 'schema_end_date': '2027-12-10T11:10:34.082884-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **License Tier 1** $49.0 (Lifetime Deal): Videos every 30 days: 30; Video hours per month: 10; Longest video: 20 min; Max AI clips recording: 1 hour; Storage: 10 GB; Priority processing: No
- **License Tier 2** $129.0 (Lifetime Deal): Videos every 30 days: 100; Video hours per month: 40; Longest video: 60 min; Max AI clips recording: 2 hours; Storage: 50 GB; Priority processing: No
- **License Tier 3** $219.0 (Lifetime Deal): Videos every 30 days: 300; Video hours per month: 100; Longest video: 3 hours; Max AI clips recording: 4 hours; Storage: 150 GB; Priority processing: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `video-editing` -> capability pool `video_gen` (capability-pools.md section 3)
- Owned tools in that pool (capabilities.csv): FlexClip [High] Code-based x2 -> Plan 2; Followr Studio [High] License Tier 3 x1; MagicFit [High] License Tier 4 x1; NinjaTools [High] License Tier 2 x2; QuickReel [High] License Tier 4 x1; Steve.AI [Med] License Tier 2 x1; Inksprout [Low] Code-based x1

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/mcp but the entry-tier list does not confirm it (unverified)
- Real limits: **4** - 1/6 entry-tier items are No/0. Key: Videos every 30 days: 30; Video hours per month: 10; Longest video: 20 min; Max AI clips recording: 1 hour
- Vendor health: **0** - 0 reviews; founded 2025-08
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Is there a limit on how many videos I can upload at once?** You can select up to 50 files per drop and keep adding more to the same batch. Your monthly quota counts finished videos, not uploads.
- **Is there a watermark?** No. Every AppSumo tier exports clean, watermark-free videos.
- **How long can each video be?** 20 minutes on Tier 1, 60 minutes on Tier 2 and 3 hours on Tier 3.
- **Why can an AI clips recording be longer than a video?** Because it isn't edited whole. A podcast, webinar or stream (up to 1 hour on Tier 1, 2 hours on Tier 2, 4 hours on Tier 3) is transcribed and cut into 3 to 20 short clips of 15 seconds to 3 minutes. Each clip counts as one video; the recording itself uses none.
- **Is there a limit on hours of video?** Tier 1 includes 10 hours, Tier 2 40 hours and Tier 3 100 hours of video every 30 days, counted by each video's original length, alongside the video count: whichever runs out first. Extra videos you buy add to the video count, not the hours. The Billing page shows what's left.
- **Is there a storage limit?** Tier 1 stores up to 10 GB, Tier 2 50 GB and Tier 3 150 GB of uploads, finished videos and Library clips. Nothing is ever deleted for you: at the limit, delete videos you've downloaded or upgrade your tier.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 2 | |
| Real limits | 10 | 4 | |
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

_Next: read full Q&A with `python3 qa_fetch.py batchedits` then `python3 qa_scan.py batchedits`._
