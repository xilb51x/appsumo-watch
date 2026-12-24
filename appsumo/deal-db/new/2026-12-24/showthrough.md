# Showthrough  
https://appsumo.com/products/showthrough/

**Why in this batch:** RADAR (labs); price $69.0 -> $39.0; Plus price $62.1 -> $35.1; tiers [['1 Code', 69.0]] -> [['Individual Plan', 39.0], ['Team Plan', 69.0]]  
**Fetched:** 2026-12-24T06:32:10-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Individual Plan at $39.0 (Plus price on listing: $35.1)
- Refund window: 60 days; redeem within: None days; max stack: 2
- Rating: 5.00 from 2 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 2}; questions 5; buyers 6
- Vendor founded: 2026-11-01; dates {'start_date': '2026-11-23T08:40:06.795063-06:00', 'end_date': None, 'schema_end_date': '2027-12-24T05:32:10.295494-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Individual Plan** $39.0 (Lifetime Deal): Users: 1 person; Mac App Licenses: Includes 3 Mac app licenses; Custom domain for videos: No
- **Team Plan** $69.0 (Lifetime Deal): Users: Every team member, no per-seat pricing; Mac App Licenses: Includes 5 Mac app licenses; Custom domain for videos: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `screen-recording` -> capability pool `video_gen` (capability-pools.md section 3)
- Owned tools in that pool (capabilities.csv): FlexClip [High] Code-based x2 -> Plan 2; Followr Studio [High] License Tier 3 x1; MagicFit [High] License Tier 4 x1; NinjaTools [High] License Tier 2 x2; QuickReel [High] License Tier 4 x1; Steve.AI [Med] License Tier 2 x1; Inksprout [Low] Code-based x1; SkilledCut [unrated] Lifetime license; Repurposer [unrated] Tier 4 / Agency Lifetime (4 codes)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api but the entry-tier list does not confirm it (unverified)
- Real limits: **4** - 1/3 entry-tier items are No/0. Key: Users: 1 person; Mac App Licenses: Includes 3 Mac app licenses; Custom domain for videos: No
- Vendor health: **0** - 2 reviews, 5.00 avg; founded 2026-11
- Price/budget fit: **3** - Entry $39 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Is this really lifetime access?** Yes, you pay once and keep Showthrough for life, including all future updates to your plan.
- **Do I need a Cloudflare account?** Yes, and connecting it is a simple click on your side: sign in to Cloudflare, press Allow, and showthrough handle the rest in about 30 seconds.
- **Will Cloudflare charge me?** Showthrough stores your videos in your own free Cloudflare account, not on our servers, so you'll need a Cloudflare account with R2 (Cloudflare's storage) turned on. Our step-by-step setup guide (showthrough.com/guide) walks you through it in about 2 minutes, and it's a one-time setup: after that, w
- **Can Showthrough see the rest of my Cloudflare account?** No, Showthrough only keeps an upload key that works with the Showthrough app it created, and never sees your password, billing, domains or other storage.
- **Are there limits on recordings?** There's no limit on the number or length of recordings, and storage is limited only by your own Cloudflare account.
- **Can I export my videos?** Your recordings are files in your own Cloudflare storage, so they stay yours, and you can also download them in mp4 format.

### Top Q&A
- 2026-12-21 **Custom domain** Could I share my videos on my own (custom) domain?
  - founder: Yes, you can! I added this 4–5 days ago but forgot to update the listing here, so thanks for reminding me. I'll update it now. You can share videos on your own domain, and it's easy to connect. You'll find it in your dashboard under Profile → Your own domain. Just type your domain or subdomain and add the one record it shows you.
- 2026-12-05 **Any Update On Screenshot Image Option ?** Just following up on the screenshot option that you said you are working on. The video option actually works great but I wanted to ask you about this as well before leaving a review.
  - founder: i added that feature just yesterday and shared an update about it in the product updates. update the extension, and you'll be able to take screenshots. full-page screenshots will take a little more time because they require a new permission from chrome, but i'll add that too. for now, you can take screenshots of a selected area or the visible scree
- 2026-12-04 **Custom Domains ?** Hi, Any chance to connect our own domain and use them for the links ?
  - founder: It's already in roadmap but take some time.
- 2026-12-04 **CloudFlare Access Security Implications** Hi, I understand that you need users to give you access to part of their cloudflare but what are the security implications. In the unfortunate event of your site being hacked or breached, what is the worst-case scenario. I am very concerned about giv
  - founder: When you press Connect, we use Cloudflare's access once, only to set up what Showthrough needs (one Worker, a storage bucket and a small database). We don't store that access token, and it expires on its own, so we can't touch the rest of your account afterwards. The only thing we keep is the key for the Showthrough Worker, encrypted with a secret 
- 2026-12-03 **Are Screenshots Possible ?** I understand that your tool can record screen videos and give me a link that I can share. How about basic screenshot images with a link ? If not can you please add this ?
  - founder: added that to the roadmap: https://www.showthrough.com/roadmap. it should be live within 2–3 days. btw thanks for the idea 🫡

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

_Next: read full Q&A with `python3 qa_fetch.py showthrough` then `python3 qa_scan.py showthrough`._
