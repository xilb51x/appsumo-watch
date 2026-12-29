# Livid  
https://appsumo.com/products/livid/

**Why in this batch:** NEW deal  
**Fetched:** 2026-12-29T06:32:16-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: License Tier 1 at $39.0 (Plus price on listing: $35.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 2
- Rating: 4.90 from 63 reviews; distribution {'1': 0, '2': 1, '3': 0, '4': 3, '5': 59}; questions 192; buyers 2371
- Vendor founded: 2026-01-01; dates {'start_date': '2026-12-28T07:50:11.870646-06:00', 'end_date': '2027-01-01T12:00:00-06:00', 'schema_end_date': None, 'timer_reason': {'reason': 'General access ending', 'messaging': {'extra_large': 'Deal ends in', 'large': 'Deal ends in', 'medium': 'Deal ends in', 'small': 'Deal ends in', 'info_tip': "This deal is only in our store for a limited time. Don't miss out!"}, 'sale_ends_at': None}, 'timer_end_date': None}; ending soon: True
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **License Tier 1** $39.0 (Lifetime Deal): Storage: 200 GB; Bandwidth limit: 1 TB per month; Video resolution: 1080p HD; Add your own logo: No
- **License Tier 2** $119.0 (Lifetime Deal): Storage: 500 GB; Bandwidth limit: 2 TB per month; Video resolution: 4K; Add your own logo: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `hosting` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/make but the entry-tier list does not confirm it (unverified)
- Real limits: **4** - 1/4 entry-tier items are No/0. Key: Storage: 200 GB; Bandwidth limit: 1 TB per month; Video resolution: 1080p HD; Add your own logo: No
- Vendor health: **3** - 63 reviews, 4.90 avg; founded 2026-01
- Price/budget fit: **3** - Entry $39 vs ~$100 November discretionary (no business tool budget); refund 60 days

> AppSumo review summary: Livid offers ad-free streaming, a brand-customizable player, analytics, captions, privacy controls, and the ability to replace a published video without changing its link. New features include screen-and-camera recording via a Chrome extension, video trimming, chapters, and Showcases—shareable pages for multiple videos with public, unlisted, or password-protected access and download and commenting options. Showcases are included in both tiers, and Livid also offers a way to switch existing Vimeo embeds without updating them one by one. The available information doesn’t substantiate claims about customer ratings, storage, pricing, a money-back guarantee, or other review feedback.

### FAQ (first 6)
- **How can I customize the appearance of the Livid video player?** To customize the Livid video player, access the 'Appearance' option under your video. This allows you to adjust button, accent, icon, and text colors; add or remove your own logo; change the play button position; and show or hide controls like title, progress bar, volume, subtitles, quality, speed, 
- **How do I embed a Livid video on my website?** To embed a Livid video, open the sharing overlay from your video page and ensure the video is not set to 'Private'. Set your embed options, such as responsive or fixed size, autoplay, loop, and mute. Copy the generated embed code and paste it into your website's HTML. Livid provides specific guides 
- **Can I restrict my Livid videos to specific domains?** Yes, you can restrict your Livid videos to specific domains to prevent unauthorized playback. In the 'Share & Embed' controls of a video, use the 'Restrict embed domains' option to specify allowed domains. You can also add wildcard domains to include all sub-domains. Additionally, you can disable th
- **What advanced embedding parameters does Livid support?** Livid supports advanced embed parameters that allow you to fine-tune aspects of the player via URL parameters. These include enabling or disabling AirPlay, autoplay, background mode, Livid logo, looping, muting, picture-in-picture, play button position, and inline playback on mobile devices. Note th
- **Helpful links** - Livid Terms & Conditions - Help Center - Blog - Instagram - Reddit
- **I bought Livid on AppSumo before. What does this deal mean for me?** Your existing license: Your license keeps working exactly as it does now, and you already have all the new features below. There's nothing you need to do. Upgrading from Tier 1 to Tier 2: This is the same deal as last time, so it's only relevant if you're on Tier 1 and want to move up to Tier 2. You

### Top Q&A
- 2026-12-28 **Tier 2 storage/bandwidth mismatch in Vimeo exporter?** Hi Nic, I bought Tier 2 (500 GB storage, 2 TB/month bandwidth), but the Vimeo exporter shows "Pro 20GB Storage • 1TB bandwidth / month." My account page only says "You're on the AppSumo Tier 2 lifetime plan. One time payment" (no storage or bandwidth
  - founder: Hey Zerotto, that sounds like a little bug on the LOVE side. We'll get it looked at. Storage use is shown in Livid in the bottom left corner of the library. We don't currently show bandwidth use in the product, but will be adding it early next year. Until then we won't charge for small overages. If you continuously go over the limit then we'll make
- 2026-12-28 **Can captions show automatically when an embedded video starts, without the viewer clicking CC?** I bought Livid Tier 1 on AppSumo and I'm testing it before moving about 310 videos over from Vimeo. Many of my viewers watch with the sound off, so I need captions to show automatically when an embedded video starts, without the viewer clicking the C
  - founder: Hey Stirlinggardner, yes you can do this via a embed parameter. We support almost all of the same parameters as Vimeo, with the texttrack being the one you'll want to use. Full list of parameters available here: https://support.livid.com/article/46-advanced-embedding-parameters
- 2026-12-28 **Upgrade?** If we bought last time around, are we restricted from purchasing again or can we stackanother tier2?
  - founder: Hey Holsen, I'm afraid we don't support deal stacking. It simply comes down to keeping the offer viable long term. Thanks
- 2026-12-28 **Hi Nic! An app question for you** I’m a non-technical solo, startup founder building a SAAS app (PWA, iOS or Android) for a Client. Am I able to transition them off YouTube to have them upload all their videos in app and stay in this ecosystem for say a coach or a community Would it 
  - founder: Hi Michael, API: yes, Livid has an API. API access is only on our Premium subscription plan, not the AppSumo deal though. Hosting: we host everything. Your videos are stored with us and streamed to your app, so there's nothing for you to manage. If your users upload videos through your app, you'd be responsible for what they upload under our terms,
- 2026-12-28 **Server Location** Where are your servers located, and what is the latency for a UK audience?
  - founder: US based, but using a global CDN. If the video has never been loaded before then it'll have higher latency on the first load. This drops off as it gets cached on the CDN

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 2 | |
| Real limits | 10 | 4 | |
| Vendor health | 10 | 3 | |
| Passive fit | 15 |  | |
| Bots that would use it | 5 |  | |
| Side-hustle angle | 5 |  | |
| Price/budget fit | 10 | 3 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py livid` then `python3 qa_scan.py livid`._
