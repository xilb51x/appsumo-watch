# FlexStore  
https://appsumo.com/products/flexstore/

**Why in this batch:** RADAR (labs); price $35.0 -> $45.0; Plus price $31.5 -> $40.5; tiers [['1 Code', 35.0]] -> [['1 Code', 45.0]]  
**Fetched:** 2026-12-10T23:34:19-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $45.0 (Plus price on listing: $40.5)
- Refund window: 60 days; redeem within: 60 days; max stack: 1
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 3; buyers 14
- Vendor founded: 2026-08-27; dates {'start_date': '2026-11-16T08:08:26.568563-06:00', 'end_date': None, 'schema_end_date': '2027-12-10T22:34:18.494219-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $45.0 (Lifetime Deal): production site: Up to 1; support: Standard, 6 months; Full source code: Yes; Lifetime updates: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `online-stores` -> capability pool `landing_pages` (capability-pools.md section 14)
- Owned tools in that pool (capabilities.csv): FlexiFunnels [High] License Tier 4 x1; Pagemaker [High] License Tier 3 x1; Claritee [Low] Code-based x1 -> 1 Code

### Auto-scores (0-5)
- API/webhook/MCP in tier: **0** - No API, webhook or MCP mentioned for this deal
- Real limits: **5** - 0/4 entry-tier items are No/0. Key: production site: Up to 1; support: Standard, 6 months
- Vendor health: **0** - 0 reviews; founded 2026-08
- Price/budget fit: **3** - Entry $45 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **How is FlexStore different from hosted platforms like Shopify?** Hosted platforms rent you a store and often add transaction fees on every sale. FlexStore runs on your own server: you pay once, keep your code and customer data, and pay nothing per sale beyond your payment processor's standard fees.
- **Is the mobile app included?** The iPhone and Android app source comes with FlexStore. You add your branding, build it with Expo and publish it under your own Apple Developer and Google Play accounts, which have their own fees.
- **What does one code include?** One code activates FlexStore on one production site, with the full source code, lifetime updates and 6 months of support. FlexStore adds no other fees: you only pay for your own hosting and your payment processor's card fees.
- **Which payment gateways and shipping carriers work?** Stripe, PayPal, Razorpay, Mollie, Tap, Paystack and Mercado Pago are built in, plus cash on delivery. For shipping, Shippo and Shiprocket give live rates and one-click labels. You can also set flat-rate, free and weight-based rules.
- **What do I need to run FlexStore?** Any regular web host with Nginx, Apache or Caddy, PHP, and MySQL, PostgreSQL or SQLite. The web installer checks your setup, creates the database and sets up your admin account.
- **Do I need to know how to code?** Not to run your store. Installation is a guided wizard, and everyday work like products, orders, storefront design, payments and shipping happens in the admin panel. The source code is there if you or a developer want to go further.

### Top Q&A
- 2026-11-30 **Design** Can we redesign this store using AI? Any mcp? Also, could you please create some tutorials?
  - founder: No MCP is needed for redesigning the storefront. Simply open Claude, ChatGPT, or any other coding agent and ask it to redesign the storefront. I’d recommend doing it page by page, starting with the homepage. In your prompt, include instructions like: “Redesign this page with a modern, professional UI/UX without changing any existing functionality, 
- 2026-11-21 **Does this include all the shipping Aggregators and payment options available for India?** 
  - founder: For India, ShipRocket and Razorpay is integrated.
- 2026-11-16 **Digital download file size** Hello, I see in the demo the max file size is set to 2 mb, is that the max limit, I couldn't see in the back end admin settings and product area where to increase the limit. How does that work with Digital downloads and is there a cap on the storage?
  - founder: Hello, The 2 MB limit comes from your PHP server configuration, not our application. Our app simply reads the upload limit configured in PHP. To increase it, update these values in your php.ini file: upload_max_filesize = 100M post_max_size = 100M You can set these values according to your needs. Restart PHP-FPM or Apache after making the changes. 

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

_Next: read full Q&A with `python3 qa_fetch.py flexstore` then `python3 qa_scan.py flexstore`._
