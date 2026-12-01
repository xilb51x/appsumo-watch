# Greenbubble  
https://appsumo.com/products/greenbubble/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-01T14:25:30-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Startup at $99.0 (Plus price on listing: $89.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 5
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 2
- Vendor founded: 2025-11-29; dates {'start_date': '2026-12-01T09:34:52.117647-06:00', 'end_date': None, 'schema_end_date': '2027-12-01T13:24:32.678485-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Startup** $99.0 (Lifetime Deal): WhatsApp numbers: 1; Team members: 2; Contacts: 5,000; Broadcasts per month: 25,000; Chatbot flows: 3; Drip campaigns: 2; WhatsApp Flows & Catalog: No; API and webhooks: No; Analytics: Basic; Support: ✓; Workspaces: 1
- **Growth** $199.0 (Lifetime Deal): WhatsApp numbers: 3; Team members: 10; Contacts: 25,000; Broadcasts per month: 100,000; Chatbot flows: 10; Drip campaigns: 5; WhatsApp Flows & Catalog: Yes; API and webhooks: Yes; Analytics: Advanced; Support: ✓; Workspaces: 3
- **Pro** $399.0 (Lifetime Deal): WhatsApp numbers: 5; Team members: 25; Contacts: 100,000; Broadcasts per month: 500,000; Chatbot flows: 25; Drip campaigns: 15; WhatsApp Flows & Catalog: Yes; API and webhooks: Yes; Analytics: Custom; Support: Priority + onboarding; Workspaces: 5
- **Enterprise** $599.0 (Lifetime Deal): WhatsApp numbers: Unlimited; Team members: Unlimited; Contacts: Unlimited; Broadcasts per month: Unlimited; Chatbot flows: Unlimited; Drip campaigns: Unlimited; WhatsApp Flows & Catalog: Yes; API and webhooks: Yes; Analytics: ✓; Support: Dedicated manager + SLA; Workspaces: 10
- **Unlimited** $1999.0 (Lifetime Deal): WhatsApp numbers: Unlimited; Team members: Unlimited; Contacts: Unlimited; Broadcasts per month: Unlimited; Chatbot flows: Unlimited; Drip campaigns: Unlimited; WhatsApp Flows & Catalog: Yes; API and webhooks: Yes; Analytics: ✓; Support: Dedicated manager + SLA; Workspaces: 100

### Pre-fill: overlap and gap
- AppSumo subcategory `sms-marketing` -> capability pool `phone_sms` (capability-pools.md section 21)
- Owned tools in that pool (capabilities.csv): Hushed [Med] Code-based x2

### Auto-scores (0-5)
- API/webhook/MCP in tier: **1** - Entry tier says: API and webhooks: No
- Real limits: **4** - 2/11 entry-tier items are No/0. Key: WhatsApp numbers: 1; Team members: 2; Contacts: 5,000; Broadcasts per month: 25,000
- Vendor health: **0** - 0 reviews; founded 2025-11
- Price/budget fit: **2** - Entry $99 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What does Greenbubble do?** Greenbubble brings WhatsApp, Instagram, Facebook Messenger, and Telegram conversations into one workspace. Teams reply from a shared inbox, manage customer records, send campaigns, build automations, and review results without switching tools.
- **How do I connect WhatsApp?** Greenbubble uses the official WhatsApp Business onboarding flow. You connect your business account and number through Meta; it does not rely on scanning a QR code from a phone to keep the connection active.
- **Can I connect Instagram, Facebook, and Telegram as well?** Yes. You can connect professional Instagram accounts, Facebook Pages and Messenger, and Telegram bots. Each channel keeps its own capabilities while conversations appear in the same team workspace.
- **Do I need a developer to get started?** No. Replying to customers, building automations, running campaigns, and managing contacts is available through the Greenbubble interface. Developers can use API v2 and webhooks for custom connections.
- **How does the shared inbox work?** The Unibox shows conversations from every connected channel with the customer record, assignment, internal notes, tags, delivery state, and previous messages, so support, sales, and marketing can work together.
- **Can Greenbubble work with an AI assistant through MCP?** Yes. An MCP-compatible AI assistant can use Greenbubble tools to find conversations and contacts, send messages, run existing campaigns, and help create draft automations, following the permissions of the API key used.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 1 | |
| Real limits | 10 | 4 | |
| Vendor health | 10 | 0 | |
| Passive fit | 15 |  | |
| Bots that would use it | 5 |  | |
| Side-hustle angle | 5 |  | |
| Price/budget fit | 10 | 2 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py greenbubble` then `python3 qa_scan.py greenbubble`._
