# Kayk  
https://appsumo.com/products/kayk/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-19T06:32:19-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Builder lifetime at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 1; buyers 0
- Vendor founded: 2026-06-15; dates {'start_date': '2026-12-18T09:51:53.150752-06:00', 'end_date': None, 'schema_end_date': '2027-12-19T05:32:19.447898-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Builder lifetime** $49.0 (Lifetime Deal): AI starter credits: 100; Projects: 10; Team seats: 1; Custom Domains: ✗; GitHub sync: No; Figma import: No; Netlify deployment: No; Team roles: No; Priority support: No
- **Studio lifetime** $99.0 (Lifetime Deal): AI starter credits: 250; Projects: 25; Team seats: 1; Custom Domains: 1; GitHub sync: Yes; Figma import: Yes; Netlify deployment: Yes; Team roles: No; Priority support: No
- **Agency lifetime** $199.0 (Lifetime Deal): AI starter credits: 600; Projects: 50; Team seats: 5; Custom Domains: 3; GitHub sync: Yes; Figma import: Yes; Netlify deployment: Yes; Team roles: Yes; Priority support: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `app-directory-builders` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api but the entry-tier list does not confirm it (unverified)
- Real limits: **3** - 5/9 entry-tier items are No/0. Key: AI starter credits: 100; Projects: 10; Team seats: 1; Custom Domains: ✗
- Vendor health: **0** - 0 reviews; founded 2026-06
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What is Kayk?** Kayk is an AI-powered website and web app builder. Describe what you want to build, refine the generated project in a live preview, connect backend services when needed, and publish or export your code.
- **Do I need to know how to code?** No. You can describe your project and request changes in plain language. Developers can also open and edit the source code directly.
- **What types of projects can I build?** You can create landing pages, portfolios, dashboards, internal tools, SaaS MVPs, booking apps, and online stores. More complex applications may require additional configuration and testing.
- **Can I download and host my own code?** Yes. Kayk lets you download your project's source code and host it independently. GitHub sync is also available, subject to plan access.
- **Can I connect a custom domain?** Yes. Custom domains are supported on eligible plans. You can also publish to a Kayk subdomain.
- **Does Kayk support databases, authentication, and payments?** Yes. Kayk supports integrations with Supabase for databases, authentication, and storage, and with Stripe and PayPal for payments. You may need to configure your own accounts and credentials.

### Top Q&A
- 2026-12-18 **GSAP/3D support, hosting/staging/backups, domain limits vs. projects, and how Kayk beats other vibe-coding tools?** Hi Nigel, Excited to see Kayk on AppSumo! Before buying, I have a few quick questions: 1. GSAP & 3D: Does the sandbox natively support npm packages like GSAP, Three.js, or React Three Fiber for scroll animations and 3D effects? 2. Projects vs. Domain
  - founder: Hi! Thanks for checking out Kayk. Happy to clarify before you buy. 1. GSAP and 3D. Kayk’s React sandbox can add browser-compatible npm packages, including libraries like GSAP, Three.js, and React Three Fiber. They’re added per project. For more complex 3D work, compatibility and performance depend on the package versions, the scene, and the visitor

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 2 | |
| Real limits | 10 | 3 | |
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

_Next: read full Q&A with `python3 qa_fetch.py kayk` then `python3 qa_scan.py kayk`._
