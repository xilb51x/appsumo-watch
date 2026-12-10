# ReelCap  
https://appsumo.com/products/reelcap/

**Why in this batch:** RADAR (labs); price $29.0 -> $25.0; Plus price $26.1 -> $22.5; tiers [['1 Code', 29.0], ['2 Codes', 58.0], ['3 Codes', 87.0]] -> [['1 Code', 25.0], ['2 Codes', 50.0], ['3 Codes', 75.0]]  
**Fetched:** 2026-12-10T12:12:02-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $25.0 (Plus price on listing: $22.5)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 1; buyers 0
- Vendor founded: 2026-08-01; dates {'start_date': '2026-12-03T14:48:47.077993-06:00', 'end_date': None, 'schema_end_date': '2027-12-10T11:12:01.708629-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $25.0 (Lifetime Deal): Caption minutes/month: 150 min; Scheduled posts/month: 30/mo; Magic Clips: 10 shorts/mo; Export quality: 1080p
- **2 Codes** $50.0 (Lifetime Deal): Caption minutes/month: 500 min; Scheduled posts/month: 150/mo; Magic Clips: Unlimited; Export quality: 4K 60fps
- **3 Codes** $75.0 (Lifetime Deal): Caption minutes/month: 1,500 min; Scheduled posts/month: 500/mo; Magic Clips: Unlimited; Export quality: 4K 60fps

### Pre-fill: overlap and gap
- AppSumo subcategory `ai-video` -> capability pool `video_gen` (capability-pools.md section 3)
- Owned tools in that pool (capabilities.csv): FlexClip [High] Code-based x2 -> Plan 2; Followr Studio [High] License Tier 3 x1; MagicFit [High] License Tier 4 x1; NinjaTools [High] License Tier 2 x2; QuickReel [High] License Tier 4 x1; Steve.AI [Med] License Tier 2 x1; Inksprout [Low] Code-based x1

### Auto-scores (0-5)
- API/webhook/MCP in tier: **0** - No API, webhook or MCP mentioned for this deal
- Real limits: **5** - 0/4 entry-tier items are No/0. Key: Caption minutes/month: 150 min; Scheduled posts/month: 30/mo; Magic Clips: 10 shorts/mo; Export quality: 1080p
- Vendor health: **0** - 0 reviews; founded 2026-08
- Price/budget fit: **4** - Entry $25 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Do you offer a free plan or trial?** No — ReelCap is a paid creator workspace. This AppSumo lifetime deal gives you permanent access to your chosen tier with monthly resetting caption and scheduling limits, backed by AppSumo's 60-day money-back guarantee.
- **Can I connect multiple YouTube channels?** Yes. Tier 1 includes 1 YouTube channel, Tier 2 supports up to 3 YouTube channels, and Tier 3 supports up to 10 YouTube channels. You can choose which channel to publish or schedule each video to directly inside ReelCap.
- **What platforms does ReelCap publish to?** YouTube Shorts . Connect your own accounts in Settings, then publish or bulk-schedule your videos (and static images auto-converted to vertical Shorts ) directly from ReelCap.
- **How do YouTube connections work?** You sign in with Google when you choose to connect. ReelCap uploads videos you select to your chosen YouTube channel , and pulls live views and engagement into your Analytics dashboard.
- **How accurate are the captions and which languages are supported?** ReelCap captions at 99% accuracy across 99 spoken languages (available via Auto Detect or the Spoken language selector in the Studio editor), with word-level timing and 16 viral caption styles.
- **Can I monetize videos made with ReelCap?** Yes. Everything you export is 100% yours — cleared for commercial use and platform monetization.

### Top Q&A
- 2026-12-09 **Is the Image-to-Shorts feature unlimited? Are there any monthly credits or video generation limits?** 
  - founder: No, It convert ststic photos to a video thats it Go to schedule tab and upload a photo it will turn it to a reel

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
| Price/budget fit | 10 | 4 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py reelcap` then `python3 qa_scan.py reelcap`._
