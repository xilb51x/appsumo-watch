# Reelfolio  
https://appsumo.com/products/reelfolio/

**Why in this batch:** RADAR (labs); price $49.0 -> $59.0; Plus price $44.1 -> $53.1; tiers [['Tier 1', 49.0], ['Tier 2', 99.0]] -> [['Tier 1', 59.0], ['Tier 2', 129.0], ['Tier 3', 149.0], ['Tier 4', 249.0]]  
**Fetched:** 2026-12-19T06:32:35-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Tier 1 at $59.0 (Plus price on listing: $53.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 4
- Rating: 4.33 from 3 reviews; distribution {'1': 0, '2': 0, '3': 1, '4': 0, '5': 2}; questions 3; buyers 21
- Vendor founded: 2025-06-14; dates {'start_date': '2026-12-02T12:02:22.369138-06:00', 'end_date': None, 'schema_end_date': '2027-12-19T05:32:34.995137-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Tier 1** $59.0 (Lifetime Deal): Video exports per month: 10; Export quality: 1080p; Device mockup videos: No; Connect AI and API: No; Website embeds: No
- **Tier 2** $129.0 (Lifetime Deal): Video exports per month: 30; Export quality: Up to 4K; Device mockup videos: Yes; Connect AI and API: No; Website embeds: No
- **Tier 3** $149.0 (Lifetime Deal): Video exports per month: 100; Export quality: Up to 4K; Device mockup videos: Yes; Connect AI and API: Yes; Website embeds: Yes
- **Tier 4** $249.0 (Lifetime Deal): Video exports per month: Unlimited; Export quality: Up to 4K; Device mockup videos: Yes; Connect AI and API: Yes; Website embeds: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `video-editing` -> capability pool `video_gen` (capability-pools.md section 3)
- Owned tools in that pool (capabilities.csv): FlexClip [High] Code-based x2 -> Plan 2; Followr Studio [High] License Tier 3 x1; MagicFit [High] License Tier 4 x1; NinjaTools [High] License Tier 2 x2; QuickReel [High] License Tier 4 x1; Steve.AI [Med] License Tier 2 x1; Inksprout [Low] Code-based x1; SkilledCut [unrated] Lifetime license

### Auto-scores (0-5)
- API/webhook/MCP in tier: **1** - Entry tier says: Connect AI and API: No
- Real limits: **3** - 3/5 entry-tier items are No/0. Key: Video exports per month: 10; Export quality: 1080p; Device mockup videos: No; Connect AI and API: No
- Vendor health: **0** - 3 reviews, 4.33 avg; founded 2025-06
- Price/budget fit: **3** - Entry $59 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Is this lifetime access?** Yes. You pay once and keep every feature in your tier, plus every new template as it's released.
- **What is the difference between the tiers?** Tier 1 gets 10 exports a month in 1080p. Tier 2 gets 30 a month, up to 4K, and device mockup videos. Tier 3 gets 100 a month and adds Connect AI, the API and website embeds. Tier 4 gets unlimited exports. Every tier gets all templates, the timeline, every aspect ratio and no watermark.
- **What happens when I reach my exports for the month?** Exports pause until the 1st of the next month, when the count resets. Your projects stay, and you can upgrade to a higher tier on AppSumo any time.
- **I bought Reelfolio before these tiers. Does my plan change?** No. You keep exactly what you bought. The earlier Tier 1 keeps 20 exports a month with every feature, and the earlier Tier 2 keeps unlimited exports with every feature, so it has nothing left to upgrade to.
- **What files can I upload?** Images in JPG, PNG, WEBP or AVIF up to 64 MB, and videos in MP4, WEBM or MOV up to 100 MB.
- **Can I make device mockups?** Yes, on Tier 2 and up. Paste your site's URL, pick a scene or a 3D device, and capture it as an MP4. Mockup downloads count as exports.

### Top Q&A
- 2026-12-08 **Does this include everything in studio?** I wanted to know if tier 2 was including everything in studio and all the future updates?
  - founder: Hi, yes. Your deal includes every future update to Reelfolio at no extra cost: new templates as they come out, plus new features and improvements to the editor and mockups.
- 2026-12-04 **questions** If I use your tool to post a portfolio, images, or a reel on a website. How do I do that through your platform? Can I create an iframe, or can I export a video? If it only exports as a video, is there a way to export as a GIF? For a website, a GIF co
  - founder: Reelfolio exports MP4 or WebM, which load faster and look sharper on a website than a GIF. We don't plan to add GIF export. We are planning a transparent background option, so a reel can sit right on your page, and maybe an iframe embed too. Would either of those work for you?
- 2026-12-05 **Whether new features update in the future are included in lifetime deal?** Whether new features update in the future are included in lifetime deal?
  - founder: Hi, yes. Your deal includes every future update to Reelfolio at no extra cost: new templates as they come out, plus new features and improvements to the editor and mockups.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 1 | |
| Real limits | 10 | 3 | |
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

_Next: read full Q&A with `python3 qa_fetch.py reelfolio` then `python3 qa_scan.py reelfolio`._
