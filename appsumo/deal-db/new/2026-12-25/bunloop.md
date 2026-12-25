# Bunloop  
https://appsumo.com/products/bunloop/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-25T06:31:43-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Starter at $69.0 (Plus price on listing: $62.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 4
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-06-01; dates {'start_date': '2026-12-24T09:04:17.919587-06:00', 'end_date': None, 'schema_end_date': '2027-12-25T05:30:48.513586-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Starter** $69.0 (Lifetime Deal): Projects: 1; Team seats: 3; Stored contacts: 5,000; In-app messages: No; App Inbox: No; Web push: No; Mobile push: No
- **Growth** $175.0 (Lifetime Deal): Projects: 3; Team seats: 10; Stored contacts: 25,000; In-app messages: Yes; App Inbox: Yes; Web push: Yes; Mobile push: Yes; SMS: Managed pilot
- **Scale** $441.0 (Lifetime Deal): Projects: 10; Team seats: 25; Stored contacts: 100,000; In-app messages: Yes; App Inbox: Yes; Web push: Yes; Mobile push: Yes; SMS: Managed pilot
- **Enterprise** $999.0 (Lifetime Deal): Projects: 25; Team seats: Unlimited; Stored contacts: 250,000; In-app messages: Yes; App Inbox: Yes; Web push: Yes; Mobile push: Yes; SMS: Managed pilot

### Pre-fill: overlap and gap
- AppSumo subcategory `live-chat` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/webhook but the entry-tier list does not confirm it (unverified)
- Real limits: **3** - 4/7 entry-tier items are No/0. Key: Projects: 1; Team seats: 3; Stored contacts: 5,000; In-app messages: No
- Vendor health: **0** - 0 reviews; founded 2026-06
- Price/budget fit: **2** - Entry $69 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **How do I activate my AppSumo license?** Open Bunloop in your AppSumo purchases and choose Activate. Sign in to Bunloop or create an account and verify your email. Select a project you own, then choose Apply lifetime plan.
- **What counts toward my contact limit?** Your stored contact allowance is shared across your projects. Contacts added through forms, imports, or the API count when added. Live-chat-only contacts start counting if you reach them through a journey, broadcast, or transactional message. Incoming chats and support replies are included.
- **Is SMS included?** Growth, Scale, and Enterprise teams can apply for Bunloop’s managed Twilio SMS pilot. Participation requires pilot approval, an approved sender, and recorded recipient consent. SMS delivery is billed separately.
- **What is Kota?** Kota is Bunloop's AI agent that answers common customer questions in live chat using approved Help Center guides. When Kota can't help, a teammate can take over the conversation in Shared Inbox with the full thread in view.
- **How do journeys decide what message to send next?** Journeys trigger from real product events, like a trial signup, a failed upload, or a first project created, and use that activity in segment rules or journey conditions to choose the next step, such as a setup guide or a teammate invite prompt.
- **What channels can I message customers on?** Starter and up: - Live chat for support on your site - Email campaigns for onboarding, announcements, and other follow-ups - Transactional email for receipts, confirmations, and account notices Growth, Scale, and Enterprise also include: - In-app messages for prompts and announcements within your pr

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
| Price/budget fit | 10 | 2 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py bunloop` then `python3 qa_scan.py bunloop`._
