# VidBrain  
https://appsumo.com/products/vidbrain/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-12T22:05:37-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: License Tier 1 at $79.0 (Plus price on listing: $71.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-11-14; dates {'start_date': '2026-12-12T13:56:28.992661-06:00', 'end_date': None, 'schema_end_date': '2027-12-12T21:04:44.305671-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **License Tier 1** $79.0 (Lifetime Deal): Answers a month: 40; AI transcription: Credit packs: 4 credits a minute; New videos a month: 10, then 1 credit each; Stored transcripts: 50 MB; Public views a month: 300; Live embeds: 25; App page loads a month: 1,000; Credit packs: Available
- **License Tier 2** $149.0 (Lifetime Deal): Answers a month: 100; AI transcription: Credit packs: 4 credits a minute; New videos a month: 15, then 1 credit each; Stored transcripts: 100 MB; Public views a month: 500; Live embeds: 50; App page loads a month: 1,500; Credit packs: Available
- **License Tier 3** $249.0 (Lifetime Deal): Answers a month: 150; AI transcription: Credit packs: 4 credits a minute; New videos a month: 25, then 1 credit each; Stored transcripts: 200 MB; Public views a month: 1,000; Live embeds: 100; App page loads a month: 2,000; Credit packs: Available

### Pre-fill: overlap and gap
- AppSumo subcategory `ai-video` -> capability pool `video_gen` (capability-pools.md section 3)
- Owned tools in that pool (capabilities.csv): FlexClip [High] Code-based x2 -> Plan 2; Followr Studio [High] License Tier 3 x1; MagicFit [High] License Tier 4 x1; NinjaTools [High] License Tier 2 x2; QuickReel [High] License Tier 4 x1; Steve.AI [Med] License Tier 2 x1; Inksprout [Low] Code-based x1

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions make but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/8 entry-tier items are No/0. Key: Answers a month: 40; AI transcription: Credit packs: 4 credits a minute; New videos a month: 10, then 1 credit each; Stored transcripts: 50 MB
- Vendor health: **0** - 0 reviews; founded 2026-11
- Price/budget fit: **2** - Entry $79 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What does lifetime access mean?** You can use VidBrain for as long as it is offered, and your tier's monthly allowance is guaranteed for 3 years from activation. After that you keep the app and every feature that doesn't use AI, and you can buy credit packs for more answers.
- **Does VidBrain need the video to have captions?** It works best when a YouTube video has captions, and quote checks and receipt pages need the video's own captions. Videos without captions can use AI transcription with approximate timestamps, paid with credit packs at 4 credits a minute of video plus 1 credit a request, or you can paste a transcrip
- **Which videos work?** Public YouTube videos, including Shorts and finished live streams. Private and members-only videos can't be read.
- **What counts as an answer?** One chat reply, or one chapters, quiz or key-moments page, and answers are written by our fast model; an answer about a very long video counts as more than one, by its size. Allowances renew on the 1st of each month (UTC) and unused answers do not carry over.
- **What happens when I reach a limit?** The app tells you which limit you reached, and nothing is deleted or charged automatically. Answers and new videos can carry on with a one-time credit pack (1 credit each); other monthly limits reopen on the 1st (UTC). Stored transcripts and live embeds are totals, not monthly; turn an embed off to 
- **Does a matching quote prove the statement is true?** No. A match shows the words are in our saved copy of the captions, which can mishear, so listen to the moment before you print it.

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
| Price/budget fit | 10 | 2 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py vidbrain` then `python3 qa_scan.py vidbrain`._
