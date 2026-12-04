# Agentic Seven  
https://appsumo.com/products/agentic-seven/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-04T14:50:16-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2024-05-17; dates {'start_date': '2026-12-04T08:57:15.346096-06:00', 'end_date': None, 'schema_end_date': '2027-12-04T13:50:16.204082-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $49.0 (Lifetime Deal): AI replies per month: 750; AI articles per month: 15; Seats: 3; Apps: 2; Help centers: 1; Workspaces: 1
- **2 Codes** $98.0 (Lifetime Deal): AI replies per month: 1,500; AI articles per month: 30; Seats: 6; Apps: 4; Help centers: 2; Workspaces: 1
- **3 Codes** $147.0 (Lifetime Deal): AI replies per month: 3,000; AI articles per month: 60; Seats: 10; Apps: 10; Help centers: 3; Workspaces: 3

### Pre-fill: overlap and gap
- AppSumo subcategory `helpdesk` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/mcp/webhook/zapier/make but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/6 entry-tier items are No/0. Key: AI replies per month: 750; AI articles per month: 15; Seats: 3; Apps: 2
- Vendor health: **1** - 0 reviews; founded 2024-05
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Does the AI change things in my app without asking?** No. Read tools run automatically, but any change needs the customer to approve it in chat or an admin to approve it in the inbox.
- **What happens when I reach my monthly AI reply limit?** New conversations go to your team, so nobody is left without an answer.
- **What counts as an AI reply?** Each message the agent sends counts as one AI reply.
- **Which apps can I connect?** Any web app: Shopify embedded apps, React or plain HTML, with guides for WordPress, Webflow, Wix, Squarespace, Bubble and Google Tag Manager.
- **Is my data used to train AI models?** No. Agentic Seven doesn't train models on your data, and Anthropic's API doesn't use data sent through it for training.
- **How are credentials and customer data protected?** Credentials are encrypted with AES-256-GCM, data travels over HTTPS, and each workspace is kept separate.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 2 | |
| Real limits | 10 | 5 | |
| Vendor health | 10 | 1 | |
| Passive fit | 15 |  | |
| Bots that would use it | 5 |  | |
| Side-hustle angle | 5 |  | |
| Price/budget fit | 10 | 3 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py agentic-seven` then `python3 qa_scan.py agentic-seven`._
