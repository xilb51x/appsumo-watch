# GetFluxly  
https://appsumo.com/products/getfluxly/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-07T06:31:28-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $59.0 (Plus price on listing: $53.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2025-10-01; dates {'start_date': '2026-12-06T23:41:25.444828-06:00', 'end_date': None, 'schema_end_date': '2027-12-07T04:45:55.857787-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $59.0 (Lifetime Deal): Customer profiles: 2,500; Workspaces: 1; Generous AI budget: In all plans; Email sends: Unlimited, via your own provider; Event capture: In all plans; Live segments: In all plans; Automations: In all plans; Broadcasts: In all plans; Funnel and revenue track: In all plans
- **2 Codes** $118.0 (Lifetime Deal): Customer profiles: 10,000; Workspaces: 3; Generous AI budget: In all plans; Email sends: Unlimited, via your own provider; Event capture: In all plans; Live segments: In all plans; Automations: In all plans; Broadcasts: In all plans; Funnel and revenue track: In all plans
- **3 Codes** $177.0 (Lifetime Deal): Customer profiles: 25,000; Workspaces: 5; Generous AI budget: In all plans; Email sends: Unlimited, via your own provider; Event capture: In all plans; Live segments: In all plans; Automations: In all plans; Broadcasts: In all plans; Funnel and revenue track: In all plans

### Pre-fill: overlap and gap
- AppSumo subcategory `email-marketing` -> capability pool `email_sending` (capability-pools.md section 6)
- Owned tools in that pool (capabilities.csv): SendFox [High] License Tier 1 x1; SendFox Tier 1 - Plus Exclusive x1

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/9 entry-tier items are No/0. Key: Customer profiles: 2,500; Workspaces: 1; Generous AI budget: In all plans; Email sends: Unlimited, via your own provider
- Vendor health: **0** - 0 reviews; founded 2025-10
- Price/budget fit: **3** - Entry $59 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **How does GetFluxly capture events?** The browser SDK autocaptures pageviews, clicks and form submits, and the HTTP events API takes trusted server events like signups and payments. Both land on the same customer profile, so a backend-only event can still trigger an email.
- **Does the AI see my customers' personal data?** No. It works from reserved traits and the structure of your templates, automations and segments, so raw PII and event data never leave GetFluxly.
- **Does the AI activate automations on its own?** No. AI drafts automations, emails, segments and funnels from plain language, but nothing runs until a person reviews and approves it.
- **What email providers can I use?** Bring your own sender: Amazon SES, Resend, Mailgun, SMTP2GO or any custom SMTP server. GetFluxly checks DKIM, SPF and DMARC for you.
- **Is GetFluxly GDPR friendly?** Yes. GetFluxly tracks only the events you send, handles unsubscribes and suppression automatically, and can erase a profile and its event history in one call.
- **What if GetFluxly is not a fit for me?** You can request a full refund through AppSumo within 60 days of purchase.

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

_Next: read full Q&A with `python3 qa_fetch.py getfluxly` then `python3 qa_scan.py getfluxly`._
