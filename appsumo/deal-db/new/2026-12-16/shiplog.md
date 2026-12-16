# Shiplog  
https://appsumo.com/products/shiplog/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-16T00:09:20-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 1
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-03-20; dates {'start_date': '2026-12-15T06:08:18.265997-06:00', 'end_date': None, 'schema_end_date': '2027-12-15T23:09:19.700925-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $49.0 (Lifetime Deal): Unlimited apps: Yes; AI agent API access: Yes; Read analytics: Yes; Remove Shiplog branding: Yes; Widget customization: Yes; Custom changelog colors: Yes; Unlimited updates: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `dev-utilities` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **5** - Entry tier lists: AI agent API access: Yes
- Real limits: **5** - 0/7 entry-tier items are No/0. Key: Unlimited apps: Yes; AI agent API access: Yes; Read analytics: Yes; Remove Shiplog branding: Yes
- Vendor health: **0** - 0 reviews; founded 2026-03
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Is this a subscription?** No. Starter and Pro are one-time payments. Pay once and the features are yours for the life of the product.
- **Can I use Shiplog for free?** Yes. You can manage one app and publish unlimited updates on the free plan.
- **When should I upgrade?** Upgrade when you need more apps, want to remove Shiplog branding, or want read analytics.
- **Do you charge per user?** No. Pricing is based on your apps, not your users.
- **What currencies do you support?** Plans are priced in USD and CAD. You can pick your currency at checkout.
- **Is the widget open source?** Yes, the embeddable updates widget is open source under MIT on GitHub, so you can audit exactly what you embed.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 5 | |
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

_Next: read full Q&A with `python3 qa_fetch.py shiplog` then `python3 qa_scan.py shiplog`._
