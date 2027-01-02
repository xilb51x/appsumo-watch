# BildX  
https://appsumo.com/products/bildx/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2027-01-02T06:31:33-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: BildX Launch Pack at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 1
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-04-13; dates {'start_date': '2027-01-01T19:12:47.867115-06:00', 'end_date': None, 'schema_end_date': '2028-01-02T05:31:28.964399-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **BildX Launch Pack** $49.0 (Lifetime Deal): One-time credits: 1,000; Bix storyboard review: Yes; Image Ads: Uses credits; AI video renders: Uses credits; Browser video editor: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `video-editing` -> capability pool `video_gen` (capability-pools.md section 3)
- Owned tools in that pool (capabilities.csv): FlexClip [High] Code-based x2 -> Plan 2; Followr Studio [High] License Tier 3 x1; MagicFit [High] License Tier 4 x1; NinjaTools [High] License Tier 2 x2; QuickReel [High] License Tier 4 x1; Steve.AI [Med] License Tier 2 x1; Inksprout [Low] Code-based x1; SkilledCut [unrated] Lifetime license; Repurposer [unrated] Tier 4 / Agency Lifetime (4 codes)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/mcp/make but the entry-tier list does not confirm it (unverified)
- Real limits: **2** - 0/5 entry-tier items are No/0. Key: One-time credits: 1,000; Image Ads: Uses credits; AI video renders: Uses credits
- Vendor health: **0** - 0 reviews; founded 2026-04
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **How does Bix create a video ad?** Start with a product link or photos and describe the ad you want. Bix drafts a storyboard in chat. You can revise individual shots before rendering the video.
- **Can I create ads from ChatGPT or Claude?** Yes. Connect BildX through MCP to plan and create ads from ChatGPT or Claude. Start with a product, brief, or reference ad.
- **Can I change one shot without starting over?** Yes. Ask Bix for a different opening, a closer product shot, or another change to an individual scene. You can review the revised storyboard before rendering.
- **Can I make static ads and avatar videos?** Yes. Image Ads turns product photos into static ads. Talking Avatar turns a script into a video with an AI presenter.
- **What is included in the BildX free trial?** The 7-day trial on the BildX website includes 100 credits and requires no card. Trial downloads are watermarked.
- **How does BildX differ from a traditional video editor?** BildX can start from a product link or photos and help you build the storyboard and generate ad shots. A traditional editor is useful when you already have footage to cut, arrange, or caption.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 2 | |
| Real limits | 10 | 2 | |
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

_Next: read full Q&A with `python3 qa_fetch.py bildx` then `python3 qa_scan.py bildx`._
