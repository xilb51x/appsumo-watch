# CatchMeet  
https://appsumo.com/products/catchmeet/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-04T06:31:26-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $149.0 (Plus price on listing: $134.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 1
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-04-08; dates {'start_date': '2026-12-03T11:52:01.868936-06:00', 'end_date': None, 'schema_end_date': '2027-12-04T05:00:42.592059-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $149.0 (Lifetime Deal): Live hours/mo: 40; Tracked topics: 15; Devices: 3; AI chat msgs/mo: 500; Translation hrs/mo: 12; Recording limit, hours: 8; Context profiles: 10; Documents per profile: 100; PDF pages per document: 300; Jira & Linear: Yes; Confluence integration: Yes; Claude MCP connection: Yes; Parallel meetings: 3; AI slide layouts / month: 30

### Pre-fill: overlap and gap
- AppSumo subcategory `ai-notetakers` -> capability pool `transcription_summaries` (capability-pools.md section 11)
- Owned tools in that pool (capabilities.csv): RecapioGPT [Med] Code-based x1; IKI.AI [Low] License Tier 2 x1; Laxis [Low] License Tier 1 x1; Meetgeek [Low] License Tier 1 x1; PodNotes [Low] Code-based x2 -> Starter Plan

### Auto-scores (0-5)
- API/webhook/MCP in tier: **5** - Entry tier lists: Claude MCP connection: Yes
- Real limits: **5** - 0/18 entry-tier items are No/0. Key: Live hours/mo: 40; Tracked topics: 15; Devices: 3; AI chat msgs/mo: 500
- Vendor health: **0** - 0 reviews; founded 2026-04
- Price/budget fit: **0** - Entry $149 vs ~$100 November discretionary (no business tool budget); refund 60 days — over budget

### FAQ (first 6)
- **Does CatchMeet join the meeting as a bot?** No. CatchMeet runs without a bot joining the call, so nothing is visible to other participants.
- **Where is my meeting data stored?** CatchMeet stores data on-device and is built with GDPR principles to protect personal data and privacy.
- **Can CatchMeet fact-check during a live meeting?** Yes, CatchMeet proactively fact-checks claims made in the meeting against your own connected documents, like contracts or price sheets.
- **What platforms does CatchMeet work with?** CatchMeet works with Zoom, Google Meet, Microsoft Teams, and Slack Huddles.
- **How is CatchMeet different from Fireflies, Otter or similar tools?** Most AI meeting tools help after the meeting ends and require a visible bot in the call. CatchMeet helps during the meeting too, with no bot joining and data staying on your device.
- **Does CatchMeet use my meeting data to train AI models?** No, meeting data is never used to train AI models.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 5 | |
| Real limits | 10 | 5 | |
| Vendor health | 10 | 0 | |
| Passive fit | 15 |  | |
| Bots that would use it | 5 |  | |
| Side-hustle angle | 5 |  | |
| Price/budget fit | 10 | 0 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py catchmeet` then `python3 qa_scan.py catchmeet`._
