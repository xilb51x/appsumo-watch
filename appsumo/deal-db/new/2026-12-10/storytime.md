# Storytime  
https://appsumo.com/products/storytime/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-10T12:12:33-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: License Tier 1 at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 4
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 4; buyers 6
- Vendor founded: 2026-01-01; dates {'start_date': '2026-12-07T14:47:02.290640-06:00', 'end_date': None, 'schema_end_date': '2027-12-10T11:12:32.953769-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **License Tier 1** $49.0 (Lifetime Deal): Tokens per month: 300
- **License Tier 2** $99.0 (Lifetime Deal): Tokens per month: 1,000
- **License Tier 3** $199.0 (Lifetime Deal): Tokens per month: 2,500
- **License Tier 4** $399.0 (Lifetime Deal): Tokens per month: 6,000

### Pre-fill: overlap and gap
- AppSumo subcategory `video-editing` -> capability pool `video_gen` (capability-pools.md section 3)
- Owned tools in that pool (capabilities.csv): FlexClip [High] Code-based x2 -> Plan 2; Followr Studio [High] License Tier 3 x1; MagicFit [High] License Tier 4 x1; NinjaTools [High] License Tier 2 x2; QuickReel [High] License Tier 4 x1; Steve.AI [Med] License Tier 2 x1; Inksprout [Low] Code-based x1

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/make but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/1 entry-tier items are No/0. Key: Tokens per month: 300
- Vendor health: **0** - 0 reviews; founded 2026-01
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What kind of content can Storytime create?** Storytime edits talking-head videos you record in the studio or upload, and it can make voice-only videos from a script with your AI voice clone or a preset voice.
- **Do I need to record anything?** No. You can upload a video you already have for the AI to edit, or write a script and voice it with your AI voice clone or a preset voice.
- **What are tokens and how do they work?** Tokens are your monthly usage allowance and determine how many videos you can create each month. Your AppSumo tier sets your monthly token amount.
- **How many ways can I record?** Four: Script + Teleprompter, Answer a Question, Video Outline, and Just Record, all included on every tier.
- **Does Storytime remove filler words and silences?** Yes. It automatically detects and cuts filler words like "um" and "uh" and trims dead air and long pauses.
- **Can I export videos for different platforms?** Yes. Export in 9:16 portrait for Reels, TikTok and Shorts, or 16:9 landscape for YouTube and your site.

### Top Q&A
- 2026-12-09 **Any plans to support MCP integration and BYOK (Bring Your Own Key)?** Are there any plans to support MCP (Model Context Protocol), BYOK (Bring Your Own Key), and API/webhook integrations? It would be great to: - Connect Storytime with AI agents such as Claude through MCP. - Use our own API keys from OpenAI, Anthropic, 
  - founder: Hey santoshpandit, MCP is already live on the Lucas plan (tier 4 on AppSumo). It gives full edit access to create and edit videos through tools like Claude. Right now it's Lucas only, but we're looking at how to bring more of that to other plans over time. BYOK and public API or webhook integrations aren't available today, but those are really usef
- 2026-12-08 **Is your website plans are mapped to appsumo tiers** 
  - founder: Hey! Yes, they are. Each tier gives you one of the plans on our site, paid once instead of monthly: Tier 1: Cleo plan, 300 tokens a month Tier 2: Cleo plan, 1,000 tokens a month Tier 3: Kiro plan, 2,500 tokens a month Tier 4: Lucas plan, 6,000 tokens a month Tiers 2 to 4 get the same features and monthly tokens as the Cleo, Kiro and Lucas plans on 
- 2026-12-07 **How is the credit calculated?** 
  - founder: Hey there! At the moment, editing a video can take as little as 20 tokens for a 1 minute video with our Cleo editor. Token spend is calculated by video style and video duration. You can always purchase more tokens in bulk if you need additional usage Try it out with your videos to get an idea of how much token usage your edits would use!
- 2026-12-07 **questions** 1. Does this work only with vertical videos, or can it also edit and export long form videos in 16:9 format? 2. Does this work only with talking head videos, or can it edit clips without voice using the faceless video style? 3. I checked your website
  - founder: Hey Wonka! Happy to help here : ) 1. It works with both 16:9 and 9:16 videos, exporting videos up to 20 minutes on our Lucas plan 2. You can do faceless videos, however it works best when there is talking/dialogue 3. The key difference is our free tier has watermarks on all exports. If you're ok with that, you can use our free tier. There are also 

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

_Next: read full Q&A with `python3 qa_fetch.py storytime` then `python3 qa_scan.py storytime`._
