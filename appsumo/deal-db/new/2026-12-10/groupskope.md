# GroupSkope  
https://appsumo.com/products/groupskope/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-10T12:11:13-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 2
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-11-01; dates {'start_date': '2026-12-08T10:22:29.004222-06:00', 'end_date': None, 'schema_end_date': '2027-12-10T11:11:13.370568-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $49.0 (Lifetime Deal): Tickets with SLAs: No; SkopeAI robot: No; Team users: 3; WhatsApp numbers & groups: Unlimited; Slack/ClickUp/Jira sync: No; Keyword automation rules: No
- **2 Codes** $98.0 (Lifetime Deal): Tickets with SLAs: Yes; SkopeAI robot: Yes; Team users: 10; WhatsApp numbers & groups: Unlimited; Slack/ClickUp/Jira sync: Yes; Keyword automation rules: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `whatsapp-messaging` -> capability pool `phone_sms` (capability-pools.md section 21)
- Owned tools in that pool (capabilities.csv): Hushed [Med] Code-based x2

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api but the entry-tier list does not confirm it (unverified)
- Real limits: **3** - 4/6 entry-tier items are No/0. Key: Tickets with SLAs: No; SkopeAI robot: No; Team users: 3; WhatsApp numbers & groups: Unlimited
- Vendor health: **0** - 0 reviews; founded 2026-11
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What is GroupSkope?** A customer support tool for teams that look after customers in WhatsApp groups. Link a WhatsApp number by QR code, pick which client groups to manage, and run support from one shared inbox.
- **What does SkopeAI do?** With 2 codes (Pro), the SkopeAI robot answers from your own knowledge base, drafts by default, and hands off to a human. AI replies are paid from a prepaid AI wallet in the app at the model's token cost; AppSumo codes don't include AI credit.
- **How are tickets created?** Pro adds tickets with SLAs and keyword automation rules.
- **How much does GroupSkope cost?** On AppSumo you pay once: 1 code ($49) = Core for life with 3 users; 2 codes ($98) = Pro for life with 10 users. Nothing renews. Outside AppSumo, Core is $20/user/month and Pro is $30/user/month. No per-message fees.
- **Is there a free trial?** Yes, a 14-day free trial with no card. AppSumo buyers don't need it: redeeming your code switches your workspace to the lifetime plan right away, even mid-trial.
- **Do I need the WhatsApp Business API?** No WhatsApp Business API is needed. Link a WhatsApp number by QR code.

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

_Next: read full Q&A with `python3 qa_fetch.py groupskope` then `python3 qa_scan.py groupskope`._
