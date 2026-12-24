# AudioRinse  
https://appsumo.com/products/audiorinse/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-24T06:31:44-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Pro at $59.0 (Plus price on listing: $53.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 2
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-10-11; dates {'start_date': '2026-12-23T13:39:40.945016-06:00', 'end_date': None, 'schema_end_date': '2027-12-24T05:31:44.066811-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Pro** $59.0 (Lifetime Deal): Cloud runs a month: 100
- **Pro Plus** $119.0 (Lifetime Deal): Cloud runs a month: 200

### Pre-fill: overlap and gap
- AppSumo subcategory `music-audio` -> capability pool `music_audio` (capability-pools.md section 4)
- Owned tools in that pool (capabilities.csv): NinjaTools [High] License Tier 2 x2; Beatoven.ai [Med] License Tier 1 x1; finetuning [Med] License Tier 3 x1; Persona Music [Low] License Tier 2 x1

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions make but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/1 entry-tier items are No/0. Key: Cloud runs a month: 100
- Vendor health: **0** - 0 reviews; founded 2026-10
- Price/budget fit: **3** - Entry $59 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Does AudioRinse upload my files?** No. Everything runs on your own device in the browser. The model downloads once and processes locally, so nothing is sent to a server.
- **What counts as a download?** Saving a cleaned file counts. Dropping files, cleaning them, and listening to the before and after never count, on any plan.
- **What needs Pro?** Files longer than 10 minutes, downloading cleaned video, downloading sheet music, and more than 3 downloads a month. You can clean and preview any of these, or read and play a score, free first.
- **Can I try Pro first?** Yes. The yearly plan starts with 7 days of Pro free, once per account. Everything is free to run and preview before that, on any plan.
- **Can I pay once instead of subscribing?** Yes. A day pass is $2.99 for 24 hours of Pro on the website, charged once with nothing to cancel.
- **Can I get a refund?** Yes. Email support within 14 days of your first payment and it will be refunded.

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

_Next: read full Q&A with `python3 qa_fetch.py audiorinse` then `python3 qa_scan.py audiorinse`._
