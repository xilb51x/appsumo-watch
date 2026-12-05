# Bappfy  
https://appsumo.com/products/bappfy/

**Why in this batch:** RADAR (labs); price $49.0 -> $159.0; Plus price $44.1 -> $143.1; tiers [['1 code', 49.0], ['2 codes', 98.0], ['3 codes', 147.0]] -> [['1 code', 159.0], ['2 codes', 318.0], ['3 codes', 477.0]]  
**Fetched:** 2026-12-05T14:26:25-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 code at $159.0 (Plus price on listing: $143.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 1; buyers 4
- Vendor founded: 2026-11-06; dates {'start_date': '2026-11-29T10:14:03.239665-06:00', 'end_date': None, 'schema_end_date': '2027-12-05T13:26:24.924347-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 code** $159.0 (Lifetime Deal): Lifetime plan: Pro; Credits (never expire): 250; Screens you can build: About 25; Screens per app: 10; Apps: Unlimited
- **2 codes** $318.0 (Lifetime Deal): Lifetime plan: Pro; Credits (never expire): 750; Screens you can build: About 75; Screens per app: 10; Apps: Unlimited
- **3 codes** $477.0 (Lifetime Deal): Lifetime plan: Business; Credits (never expire): 1,500; Screens you can build: About 150; Screens per app: 20; Apps: Unlimited

### Pre-fill: overlap and gap
- AppSumo subcategory `app-directory-builders` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **0** - No API, webhook or MCP mentioned for this deal
- Real limits: **5** - 0/5 entry-tier items are No/0. Key: Lifetime plan: Pro; Credits (never expire): 250; Screens you can build: About 25; Screens per app: 10
- Vendor health: **0** - 0 reviews; founded 2026-11
- Price/budget fit: **0** - Entry $159 vs ~$100 November discretionary (no business tool budget); refund 60 days — over budget

### FAQ (first 6)
- **What is Bappfy?** Bappfy is an AI agent that builds real mobile apps from a plain-language description or from the store link of an app you like. You can preview, publish and export every app.
- **Do I need to know how to code?** No. You describe your app in the chat, approve the plan and the agent builds the screens, and developers can still export the full code.
- **How does the store link feature work?** Paste an App Store or Google Play link and Bappfy studies the app's public store page to list its core features. It then builds an original app with those features under your own name, look and texts, never the original's brand.
- **How do credits work with this deal?** Each tier includes a one-time pack of credits (250, 750 or 1,500 in total) that is added once and never expires. Building a screen uses 10 credits and an edit uses 5, and extra credit packs are available in Bappfy if you need more.
- **Can I publish my app on Google Play and the App Store?** Yes. Bappfy builds your app with your own Expo account and sends it to Google Play and TestFlight with your own developer accounts, so the app stays yours.
- **Do I own the code?** Yes. Each app is a standard Expo / React Native project that you can download as a ZIP or push to GitHub at any time.

### Top Q&A
- 2026-11-30 **Screen and Credits** Hello, Is the credits renewable monthly? Please explain more about screens. Thanks.
  - founder: Hi DayDreamer, thanks for your question. Credits: they are not monthly. With this deal, your credits are added once when you redeem your codes (300, 750 or 1,500 in total) and they never expire. If you need more later, you can buy extra credit packs in Bappfy at any time. Screens: a screen is one page of your app, for example a home page, a booking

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
| Price/budget fit | 10 | 0 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py bappfy` then `python3 qa_scan.py bappfy`._
