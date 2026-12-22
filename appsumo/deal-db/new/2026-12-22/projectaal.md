# ProjectAAL  
https://appsumo.com/products/projectaal/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-22T06:32:01-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Starter at $59.0 (Plus price on listing: $53.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 2
- Vendor founded: 2026-01-01; dates {'start_date': '2026-12-21T10:50:48.865023-06:00', 'end_date': None, 'schema_end_date': '2027-12-22T04:42:59.957304-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Starter** $59.0 (Lifetime Deal): Projects: Unlimited; AI credits per month: 5,000; Context window: 200,000 tokens; Storage: 50GB; Collaborators: Up to 5; Support: Priority email
- **Pro** $149.0 (Lifetime Deal): Projects: Unlimited; AI credits per month: 15,000; Context window: 350,000 tokens; Storage: 1TB; Collaborators: Up to 20; Support: 24/7 priority
- **Business** $299.0 (Lifetime Deal): Projects: Unlimited; AI credits per month: 35,000; Context window: 500,000 tokens; Storage: 2TB; Collaborators: Up to 50; Support: 24/7 priority

### Pre-fill: overlap and gap
- AppSumo subcategory `app-directory-builders` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/6 entry-tier items are No/0. Key: Projects: Unlimited; AI credits per month: 5,000; Context window: 200,000 tokens; Storage: 50GB
- Vendor health: **0** - 0 reviews; founded 2026-01
- Price/budget fit: **3** - Entry $59 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What is ProjectAAL?** ProjectAAL is an AI app-building and app-completion platform. You describe an app in plain English and it generates a working React and TypeScript codebase, with a database, sign-in, and deployment when your app needs them. It also takes in projects started elsewhere and left unfinished. ProjectAAL 
- **Can I build an app without knowing how to code?** Yes. You describe what you want in ordinary language and ProjectAAL writes the code, sets up the database, and deploys it. You never have to open the editor, though it's there if you want it.
- **Can I import an existing project?** Yes, start at /import. You can bring in a GitHub repository, upload a zip, pick a folder, or rebuild a live website you own or have permission to copy. ProjectAAL reports what it's built with, what's missing, and an ordered list to finish it.
- **Can ProjectAAL build a SaaS?** Yes. Subscription products are a common build: accounts and sign-in, a paywalled dashboard, Stripe subscriptions, transactional email, and an admin view, with a database using row-level security.
- **Do I own my code?** Yes. The source code your project generates is yours, to download, change, publish, or sell. You can export the full codebase on any plan and push it to your own GitHub account.
- **Can I use Stripe and my own API keys?** Yes. Any service your app talks to, Stripe, email providers, AI providers, storage, can use your own keys. They are encrypted before storage and injected as environment variables, and included when you export the project.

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

_Next: read full Q&A with `python3 qa_fetch.py projectaal` then `python3 qa_scan.py projectaal`._
