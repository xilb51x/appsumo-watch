# MIHENK Commerce  
https://appsumo.com/products/mihenk-commerce/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-05T06:31:30-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Single site at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 2
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-11-24; dates {'start_date': '2026-12-04T22:40:02.732342-06:00', 'end_date': None, 'schema_end_date': '2027-12-05T05:31:29.733287-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Single site** $49.0 (Lifetime Deal): Production sites: 1
- **Three sites** $99.0 (Lifetime Deal): Production sites: 3

### Pre-fill: overlap and gap
- AppSumo subcategory `wordpress` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **0** - No API, webhook or MCP mentioned for this deal
- Real limits: **5** - 0/1 entry-tier items are No/0. Key: Production sites: 1
- Vendor health: **0** - 0 reviews; founded 2026-11
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What do I need to run MIHENK Commerce?** You need your own hosting, domain, WordPress installation, and WooCommerce. You install the MIHENK theme and its companion Commerce Core plugin on your site. Hosting and payment processing are separate.
- **Can I try the store before buying?** Yes. Open the English storefront demo under Helpful links. Browse a category, compare items, open a product, and explore the customer account. The demo shows sample products and does not take payments.
- **How do the two AppSumo tiers differ?** The $49 tier covers one production site. The $99 tier covers three. Both include the same theme, Commerce Core plugin, three storefront layouts, and lifetime product updates and support for AppSumo buyers.
- **How does this compare with a hosted store builder?** You run the store on your own WordPress installation. WooCommerce manages the catalog and orders. MIHENK adds the storefront, product discovery tools, and customer dashboard. You choose your host and configure payments and shipping.
- **Can I use the theme on an existing WooCommerce store?** Yes. Back up your store and try the theme on a staging copy first. Check your menus, product layouts, payment gateways, shipping methods, and any custom extensions before switching your live store.
- **What is included in the demo content?** You can choose from three storefront layouts and replace the featured products and campaign content with your own. The installation package includes original MIHENK illustrations. Product photography on the live demo is for preview.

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
| Price/budget fit | 10 | 3 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py mihenk-commerce` then `python3 qa_scan.py mihenk-commerce`._
