# WebScore  
https://appsumo.com/products/webscore/

**Why in this batch:** RADAR (labs); price $49.0 -> $59.0; Plus price $44.1 -> $53.1; tiers [['License Tier 1', 49.0], ['License Tier 2', 99.0], ['License Tier 3', 159.0]] -> [['License Tier 1', 59.0], ['License Tier 2', 99.0], ['License Tier 3', 159.0]]  
**Fetched:** 2026-12-04T06:31:49-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: License Tier 1 at $59.0 (Plus price on listing: $53.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 1; buyers 0
- Vendor founded: 2026-02-10; dates {'start_date': '2026-11-05T15:44:41.517912-06:00', 'end_date': None, 'schema_end_date': '2027-12-04T05:26:52.506517-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **License Tier 1** $59.0 (Lifetime Deal): License Accounts: 1; Website scans: Unlimited; AI Conversion Audit: Credit-based; Tracked Pages: 25/website; Monitored websites: 15; Domain Metrics: Credit-based; Bonus credits: 75
- **License Tier 2** $99.0 (Lifetime Deal): License Accounts: 1; Website scans: Unlimited; AI Conversion Audit: Credit-based; Tracked Pages: 40/website; Monitored websites: 40; Domain Metrics: Credit-based; Bonus credits: 150
- **License Tier 3** $159.0 (Lifetime Deal): License Accounts: 1; Website scans: Unlimited; AI Conversion Audit: Credit-based; Tracked Pages: 50/website; Monitored websites: 100; Domain Metrics: Credit-based; Bonus credits: 300

### Pre-fill: overlap and gap
- AppSumo subcategory `dev-utilities` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions mcp but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/7 entry-tier items are No/0. Key: License Accounts: 1; Website scans: Unlimited; AI Conversion Audit: Credit-based; Tracked Pages: 25/website
- Vendor health: **0** - 0 reviews; founded 2026-02
- Price/budget fit: **3** - Entry $59 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **How is WebScore different from Google Lighthouse?** Lighthouse only measures performance. WebScore checks Performance, SEO, Accessibility, Security, Best Practices and AI Visibility in a single scan, with Domain Metrics and an AI-powered Conversion Audit on credits. You get one dashboard with prioritized fixes, historical tracking and automated monit
- **What's the difference between the tiers?** Tier 1 monitors up to 15 websites, tracks up to 25 pages per website and comes with 75 bonus credits. Tier 2 raises that to 40 websites, 40 pages and 150 credits. Tier 3 gives 100 websites, 50 pages and 300 credits. Everything else is the same on every tier: unlimited websites and scans, every repor
- **How does this deal compare to the Lifetime plan on webscore.now?** Every AppSumo tier gives you more than our own $59 Lifetime plan, which monitors 10 websites, tracks 25 pages per website and starts with 50 credits. Tier 1 costs the same $59 but monitors 15 websites and starts with 75 credits. Same product, same updates.
- **What do credits pay for?** Credits pay for the features that call paid third-party services: Domain Metrics (5 credits per fetch), the AI Conversion Audit (10 credits per device, 20 for desktop and mobile) and AI answer checks in AI Visibility (1 credit per answer). Regular scans never use credits. Your tier's bonus credits a
- **How does automated monitoring work?** Turn on monitoring for up to 15, 40 or 100 websites, depending on your tier. WebScore re-scans them daily or weekly and emails you when scores drop or new issues appear.
- **What is the AI Conversion Audit?** WebScore captures desktop and mobile screenshots of your key pages and has AI review them like a conversion (CRO) expert. You get annotated screenshots pinpointing what's costing you sign-ups and sales (unclear value proposition, weak or buried CTAs, missing trust signals, friction), each with a spe

### Top Q&A
- 2026-11-08 **Appsumo Ltd vs website ltd, new features and more.** Hi! Quick question: I see Search Insights and PDF reports are included in Tier 1, but not in Tiers 2 and 3. Is that right? A few other things I'm wondering about: How do these lifetime deals compare to the plans on your website? Are future features i
  - founder: Hey Mark! Thanks for the great questions! That was my mistake in the listing: PDF reports and Search Insights are included in all tiers. Tiers vs. website plans: The AppSumo tiers give you the same core product as the paid plans on webscore.now, at a one-time price that’s lower than the lifetime deal on our site. The difference between tiers is [nu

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

_Next: read full Q&A with `python3 qa_fetch.py webscore` then `python3 qa_scan.py webscore`._
