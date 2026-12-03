# MerchantFloor  
https://appsumo.com/products/merchantfloor/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-03T06:32:11-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $19.0 (Plus price on listing: $17.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 1
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2025-07-01; dates {'start_date': '2026-12-02T15:51:09.251643-06:00', 'end_date': None, 'schema_end_date': '2027-12-03T05:00:42.970669-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $19.0 (Lifetime Deal): 250 credits included: Yes; Up to 250 images: Yes; Up to 500 descriptions: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `shopify-tools` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/make but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/3 entry-tier items are No/0. Key: 250 credits included: Yes; Up to 250 images: Yes; Up to 500 descriptions: Yes
- Vendor health: **0** - 0 reviews; founded 2025-07
- Price/budget fit: **4** - Entry $19 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What is MerchantFloor?** MerchantFloor is an AI content toolkit designed for online retailers. It lets you create product photos, lifestyle images, product descriptions, social media content, and blogs using AI models so you can create and promote listings faster.
- **Who is it built for?** Small to mid-size e-commerce businesses selling on platforms like Shopify, Etsy, Amazon, WooCommerce, and eBay, especially solo sellers and small teams who handle their own product content and marketing.
- **How does pricing work?** New accounts start with free credits so you can try every tool at no cost. After that, you can purchase credit packs as needed, with no monthly subscriptions required.
- **Is my data safe?** Yes. You own everything you upload and create. Data is encrypted in transit and at rest, uploaded images are deleted within 24 hours, and images are never used for AI training.
- **What selling platforms does it support?** MerchantFloor isn't tied to any specific platform. Content you create can be used on Shopify, Etsy, Amazon, WooCommerce, eBay, your own website, or other marketplaces.
- **Can I edit multiple product photos at once?** Yes. You can processes up to 50 images simultaneously, and you can download all edited images in one ZIP file.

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

_Next: read full Q&A with `python3 qa_fetch.py merchantfloor` then `python3 qa_scan.py merchantfloor`._
