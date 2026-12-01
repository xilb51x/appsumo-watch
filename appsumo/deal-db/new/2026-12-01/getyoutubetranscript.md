# GetYouTubeTranscript  
https://appsumo.com/products/getyoutubetranscript/

**Why in this batch:** RADAR (labs); rating None -> 5  
**Fetched:** 2026-12-01T14:25:29-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Lifetime at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 1
- Rating: 5.00 from 1 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 1}; questions 0; buyers 1
- Vendor founded: 2024-10-04; dates {'start_date': '2026-11-26T22:36:19.992311-06:00', 'end_date': None, 'schema_end_date': '2027-12-01T13:25:29.490282-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Lifetime** $49.0 (Lifetime Deal): Credits every month, for life: 300; Minutes of AI transcription a month: 100; API rate limit: 60 req/min; Top-ups: $1.50 / 1,000 credits

### Pre-fill: overlap and gap
- AppSumo subcategory `ai-video` -> capability pool `video_gen` (capability-pools.md section 3)
- Owned tools in that pool (capabilities.csv): FlexClip [High] Code-based x2 -> Plan 2; Followr Studio [High] License Tier 3 x1; MagicFit [High] License Tier 4 x1; NinjaTools [High] License Tier 2 x2; QuickReel [High] License Tier 4 x1; Steve.AI [Med] License Tier 2 x1; Inksprout [Low] Code-based x1

### Auto-scores (0-5)
- API/webhook/MCP in tier: **5** - Entry tier lists: API rate limit: 60 req/min
- Real limits: **5** - 0/4 entry-tier items are No/0. Key: Credits every month, for life: 300; Minutes of AI transcription a month: 100; API rate limit: 60 req/min; Top-ups: $1.50 / 1,000 credits
- Vendor health: **1** - 1 reviews, 5.00 avg; founded 2024-10
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What does one code give me?** Lifetime access with 300 credits every month, on the website, the browser extension, the REST API and the MCP server. Credits refresh each month and do not roll over.
- **What is a credit?** One successful request: a transcript (website, extension or API), a page of search results, or one AI answer such as a summary, notes or a chat reply. Failed requests are never charged.
- **Can I get transcripts for videos without captions?** Yes. Generate with AI makes a transcript from the audio, at 3 credits per minute of video.
- **Which languages are supported?** Every caption language YouTube has. The transcript opens in the video's own caption language, and you can pick another caption track.
- **Can my AI agent use it?** Yes. The MCP server works with Claude, ChatGPT, Cursor and other MCP clients, and the REST API has transcript, search, channel and playlist endpoints. There is also a Zapier app and an n8n node.
- **What if I need more credits in a month?** Buy a 1,000-credit top-up for $1.50 from your dashboard. Top-ups are only charged when you buy them.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 5 | |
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

_Next: read full Q&A with `python3 qa_fetch.py getyoutubetranscript` then `python3 qa_scan.py getyoutubetranscript`._
