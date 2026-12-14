# BriefGate  
https://appsumo.com/products/briefgate/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-13T21:35:06-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Tier 1 at $39.0 (Plus price on listing: $35.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-07-16; dates {'start_date': '2026-12-13T17:15:55.328373-06:00', 'end_date': None, 'schema_end_date': '2027-12-13T20:35:06.402321-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Tier 1** $39.0 (Lifetime Deal): Active requests: 5; Storage: 5 GB; Items per request: Unlimited; Users: 1; Own domain: No; API requests per hour: 300; Invitations per day: 15
- **Tier 2** $119.0 (Lifetime Deal): Active requests: 15; Storage: 15 GB; Items per request: Unlimited; Users: 1; Own domain: No; API requests per hour: 600; Invitations per day: 30
- **Tier 3** $199.0 (Lifetime Deal): Active requests: 30; Storage: 30 GB; Items per request: Unlimited; Users: 2; Own domain: Yes; API requests per hour: 1,000; Invitations per day: 50

### Pre-fill: overlap and gap
- AppSumo subcategory `customer-onboarding` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **5** - Entry tier lists: API requests per hour: 300
- Real limits: **5** - 1/7 entry-tier items are No/0. Key: Active requests: 5; Storage: 5 GB; Items per request: Unlimited; Users: 1
- Vendor health: **0** - 0 reviews; founded 2026-07
- Price/budget fit: **3** - Entry $39 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Does my client need to create an account?** No. The client receives an email with a magic link that opens their portal in one click. No password, no registration. The session lasts 14 days so they can return later.
- **Do I need an AI agent or any code?** No. You can run everything from the browser dashboard: build the request, send the link, download results as a ZIP. If you build with agents, every MCP tool has a REST equivalent, usable from any language, CI pipeline or agent framework.
- **What counts as an active request, and what happens at the limit?** A request that is a draft, sent, or in progress. Completed and archived requests do not count, so there is no monthly cap on how many you finish. At the limit you can start another one as soon as one is completed or archived. Nothing already collected is lost or locked.
- **How are passwords and API keys handled?** Secret items are encrypted before the value reaches the database, and the key needed to read them is not stored there. A secret is shown once, in the dashboard or to your agent; later reads show only when it was revealed. Secrets expire after 30 days. This is not zero-knowledge encryption: the serve
- **Where is my data stored?** The application and database run on netcup in Nuremberg, Germany, and files are stored in Cloudflare R2 under its EU jurisdiction setting. Some sub-processors, such as e-mail delivery, are US companies; the DPA lists each one with its transfer basis. The DPA applies from signup and uses the European
- **How is this different from a form or a shared folder?** A form or a shared folder is enough for one file or a one-time questionnaire. BriefGate is for collecting several things from the same client over days: typed items, a link that needs no account, reminders that list only what is still missing, a vault for logins, and the option to send one item back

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

_Next: read full Q&A with `python3 qa_fetch.py briefgate` then `python3 qa_scan.py briefgate`._
