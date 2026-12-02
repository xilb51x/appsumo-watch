# Appushy - Smart Push Automation  
https://appsumo.com/products/appushy-smart-push-automation/

**Why in this batch:** RADAR (labs); price $9.0 -> $19.0; Plus price $8.1 -> $17.1; tiers [['1 Code', 9.0]] -> [['1 Code', 19.0]]  
**Fetched:** 2026-12-02T04:15:10-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $19.0 (Plus price on listing: $17.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 1
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 2; buyers 4
- Vendor founded: 2026-06-24; dates {'start_date': '2026-11-25T11:48:08.831251-06:00', 'end_date': None, 'schema_end_date': '2027-12-02T03:12:33.956326-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $19.0 (Lifetime Deal): Every Pro feature: Yes; Audience segments: Yes; Schedule/recurring sends: Yes; Text per channel: Yes; Site activations: 50

### Pre-fill: overlap and gap
- AppSumo subcategory `wordpress` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/5 entry-tier items are No/0. Key: Site activations: 50
- Vendor health: **0** - 0 reviews; founded 2026-06
- Price/budget fit: **4** - Entry $19 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Do I need Appilix or a paid plan to use Appushy?** No. Web Push is free, built in and needs no third-party account. Appilix is optional, for reaching a native Android or iOS app, and its Push Notification API is a paid Appilix module that needs Firebase connected on the Appilix side.
- **What does my server need for Web Push?** PHP 8.1 or higher, HTTPS, and the openssl extension with elliptic curve support. The System Health screen checks this and gives you ready-to-send text for your host if anything is missing.
- **Is Pro a subscription?** Lifetime plans are a one-time payment with lifetime updates. Yearly billing is also available at a lower upfront price.
- **Does it work for guest checkouts?** Yes. Web Push subscribers need no account at all. For Appilix, Appushy registers the order billing email automatically on the order confirmation page.
- **Do I need WooCommerce, Tutor LMS or Better Messages installed?** No. Appushy detects whichever you use and never requires any of them. New-post pushes work with no other plugin at all.
- **Why do notifications sometimes arrive a minute late?** WordPress runs background tasks when someone visits your site, so a quiet site can see a short delay. Set up a real server cron job for instant delivery. Manual sends always go out immediately.

### Top Q&A
- 2026-11-30 **Can Appushy send browser notifications in Brazilian Portuguese?** I like the idea of sending a browser notification from WordPress when a new post goes live. If a Brazilian store writes a title like “Promoção de verão”, will the title and notification body keep the accents when they reach subscribers?
  - founder: Hi there, Yes, Appushy works with any language, including Brazilian Portuguese. Titles and notification bodies are sent as UTF-8, so accents and special characters like "Promoção de verão" reach your subscribers exactly as you wrote them. Here's an example: https://prnt.sc/mwnT1k4RtwLx You can also try it yourself with the free version. Publish a t
- 2026-11-27 **404** Hello. I still see that 404 error. I've gone through that Permalink setup, but nothing happened. Could you please guide me properly how to get rid of this error and how to get this properly working?
  - founder: Hi Addy, Sorry the 404 is still showing after the permalink reset. Let's get this sorted. To find the exact cause, could you share a few details? Where does the 404 appear? For example, on the frontend, in the Appushy dashboard, when a notification is clicked, or when the service worker / manifest file loads. The URL that returns the 404 would help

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
| Price/budget fit | 10 | 4 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py appushy-smart-push-automation` then `python3 qa_scan.py appushy-smart-push-automation`._
