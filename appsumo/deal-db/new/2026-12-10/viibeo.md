# Viibeo  
https://appsumo.com/products/viibeo/

**Why in this batch:** RADAR (labs); rating None -> 5  
**Fetched:** 2026-12-10T23:34:25-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: License Tier 1 at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 2
- Rating: 5.00 from 1 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 1}; questions 1; buyers 2
- Vendor founded: 2026-06-01; dates {'start_date': '2026-12-09T12:58:27.955996-06:00', 'end_date': None, 'schema_end_date': '2027-12-10T22:34:24.688970-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **License Tier 1** $49.0 (Lifetime Deal): Faceless shorts per month: About 6; Credits per month: 240
- **License Tier 2** $98.0 (Lifetime Deal): Faceless shorts per month: About 12; Credits per month: 480

### Pre-fill: overlap and gap
- AppSumo subcategory `ai-video` -> capability pool `video_gen` (capability-pools.md section 3)
- Owned tools in that pool (capabilities.csv): FlexClip [High] Code-based x2 -> Plan 2; Followr Studio [High] License Tier 3 x1; MagicFit [High] License Tier 4 x1; NinjaTools [High] License Tier 2 x2; QuickReel [High] License Tier 4 x1; Steve.AI [Med] License Tier 2 x1; Inksprout [Low] Code-based x1

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/mcp/webhook/make but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/2 entry-tier items are No/0. Key: Faceless shorts per month: About 6; Credits per month: 240
- Vendor health: **0** - 1 reviews, 5.00 avg; founded 2026-06
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What is Viibeo?** Viibeo is an AI video maker for faceless TikTok, Reels and Shorts. Start from a prompt, a link or a trending format; it writes the script, adds a voiceover, visuals and captions, and on the Starter plan posts the video for you. No camera needed.
- **Can I automate posting?** Yes. Viibeo writes, renders and can publish to your connected TikTok, Reels and Shorts accounts, one per platform. TikTok still asks you to confirm the caption and privacy setting. Autopilot, which does this on a schedule, is not part of the lifetime deal: it starts on the Starter plan.
- **Can I make AI videos for free?** No. Viibeo has no free plan. A new account starts with a 3-day Lite trial for €1: 100 credits, about 2 or 3 videos, with clean exports. A card is required, and unless you cancel it becomes Lite at €22 a month.
- **What's the cheapest paid plan?** Lite starts at €17.50/mo on yearly billing (€22 monthly) and includes about 12 clean-export videos per month. Autopilot series start on Starter and above.
- **Who owns the videos I make?** You do. Full commercial rights, no attribution required, on paid plans.
- **Can agents create videos via MCP or REST?** Yes. Create an API key under Settings, Developers, then connect via MCP, REST or signed webhooks. Agents can create shorts, poll or get notified when ready, export and publish. Autopilot series are not part of the lifetime deal.

### Top Q&A
- 2026-12-10 **Do you have higher tier to choose?** Do you have higher tier to choose? I see your website with more opinions per month payment. Thanks.
  - founder: Hi, thanks for asking! On AppSumo there are two tiers: Tier 1 ($49) gives 240 credits a month and Tier 2 ($98) gives 480 credits a month, for AI image and stock-video shorts, voiceover, captions and clean exports. There is no higher lifetime tier. If you need more, you have two options. You can add credit packs at any time (they never expire, and t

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

_Next: read full Q&A with `python3 qa_fetch.py viibeo` then `python3 qa_scan.py viibeo`._
