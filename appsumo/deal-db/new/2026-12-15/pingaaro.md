# Pingaaro  
https://appsumo.com/products/pingaaro/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-15T03:50:51-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Starter at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 4
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2012-04-27; dates {'start_date': '2026-12-14T07:32:45.039009-06:00', 'end_date': None, 'schema_end_date': '2027-12-15T02:50:44.761276-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Starter** $49.0 (Lifetime Deal): Workspaces: 1; WhatsApp numbers: 1; Team inbox seats: 3; Contacts: 5000; Broadcast Messages /month: 10,000; AI agent replies /month: 500; Automation flows: 10; White-label branding: No; Voice AI agents: Pay-as-you-go credits; Message sending fees: Paid to Meta and your providers at cost
- **Growth** $129.0 (Lifetime Deal): Workspaces: 2; WhatsApp numbers: 2; Team inbox seats: 5; Contacts: 15,000; Broadcast Messages /month: 30,000; AI agent replies /month: 1,500; Automation flows: 30; White-label branding: No; Voice AI agents: Pay-as-you-go credits; Message sending fees: Paid to Meta and your providers at cost
- **Pro** $249.0 (Lifetime Deal): Workspaces: 5; WhatsApp numbers: 5; Team inbox seats: 10; Contacts: 50,000; Broadcast Messages /month: 100,000; AI agent replies /month: 5,000; Automation flows: Unlimited; White-label branding: No; Voice AI agents: Pay-as-you-go credits; Message sending fees: Paid to Meta and your providers at cost
- **Enterprise** $499.0 (Lifetime Deal): Workspaces: 15; WhatsApp numbers: 15; Team inbox seats: 25; Contacts: 150,000; Broadcast Messages /month: 250,000; AI agent replies /month: 12,000; Automation flows: Unlimited; White-label branding: Yes; Voice AI agents: Pay-as-you-go credits; Message sending fees: Paid to Meta and your providers at cost

### Pre-fill: overlap and gap
- AppSumo subcategory `whatsapp-messaging` -> capability pool `phone_sms` (capability-pools.md section 21)
- Owned tools in that pool (capabilities.csv): Hushed [Med] Code-based x2

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/webhook but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 1/10 entry-tier items are No/0. Key: Workspaces: 1; WhatsApp numbers: 1; Team inbox seats: 3; Contacts: 5000
- Vendor health: **2** - 0 reviews; founded 2012-04
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Do I need a separate WhatsApp Business API provider?** No, you connect your number to the official WhatsApp Cloud API through Pingaaro's setup wizard.
- **Who pays Meta's WhatsApp message fees?** Meta bills template message fees to your own WhatsApp Business account at Meta's rates, and Pingaaro adds no markup or per-message fee.
- **How do the AI replies work?** Each tier includes a number of AI agent replies that refresh every month, and you can connect your own AI provider key at any time to reply without using them.
- **Do I need the official WhatsApp Business API?** For templates, broadcasts at scale and Cloud API features, yes. Pingaroo helps connect your number through Meta's embedded signup. Other channels connect via OAuth or API keys.
- **Are voice AI agents included?** Voice agents run on pay-as-you-go call credits because every call minute has a telecom and AI cost, while every other feature is included in your tier.
- **Is there an API?** Yes, a documented REST API with API keys plus signed outbound webhooks for connecting your own systems.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 2 | |
| Real limits | 10 | 5 | |
| Vendor health | 10 | 2 | |
| Passive fit | 15 |  | |
| Bots that would use it | 5 |  | |
| Side-hustle angle | 5 |  | |
| Price/budget fit | 10 | 3 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py pingaaro` then `python3 qa_scan.py pingaaro`._
