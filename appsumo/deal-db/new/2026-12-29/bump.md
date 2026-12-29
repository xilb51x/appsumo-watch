# Bump  
https://appsumo.com/products/bump/

**Why in this batch:** RADAR (labs); price $79.0 -> $59.0; Plus price $71.1 -> $53.1; tiers [['Starter', 79.0], ['Pro', 159.0], ['Agency', 239.0]] -> [['Starter', 59.0], ['Pro', 89.0], ['Agency', 99.0]]  
**Fetched:** 2026-12-29T06:32:08-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Starter at $59.0 (Plus price on listing: $53.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2023-07-19; dates {'start_date': '2026-12-23T14:54:55.119959-06:00', 'end_date': None, 'schema_end_date': '2027-12-29T05:16:45.944407-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Starter** $59.0 (Lifetime Deal): Team seats: 1; Active clients: 25; Reminder channels: Email; AI-drafted nudges / month: 100; Accounting integrations: QuickBooks, Xero, Zoho Books; Languages: 2
- **Pro** $89.0 (Lifetime Deal): Team seats: 3; Active clients: 75; Reminder channels: Email + WhatsApp; AI-drafted nudges / month: 300; Accounting integrations: QuickBooks, Xero, Zoho Books; Languages: All 6
- **Agency** $99.0 (Lifetime Deal): Team seats: 8; Active clients: 200; Reminder channels: Email + WhatsApp; AI-drafted nudges / month: 1,000; Accounting integrations: QuickBooks, Xero, Zoho Books; Languages: All 6

### Pre-fill: overlap and gap
- AppSumo subcategory `accounting` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **0** - No API, webhook or MCP mentioned for this deal
- Real limits: **5** - 0/6 entry-tier items are No/0. Key: Team seats: 1; Active clients: 25; Reminder channels: Email; AI-drafted nudges / month: 100
- Vendor health: **1** - 0 reviews; founded 2023-07
- Price/budget fit: **3** - Entry $59 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **How is Bump different from a collections agency?** A collections agency takes a percentage of every invoice and only steps in once an account is badly overdue. Bump works every outstanding invoice from day one, chasing over email and WhatsApp, reading replies, and escalating on its own, for a flat subscription, not a cut.
- **How does chasing overdue invoices improve cash flow?** Bump follows up the moment an invoice goes overdue, and again at 30, 60 and 90 days, so earned revenue lands in your account and your cash flow stops depending on who remembers to chase.
- **What happens when an invoice passes its due date?** Bump chases automatically, escalating from a friendly nudge to a firmer tone and from email to WhatsApp as the account ages. It tracks promises to pay and payment plans, follows up on broken promises, and stops the instant the invoice is paid.
- **Is Bump an AI agent?** Yes, Bump is a team of AI agents for accounts receivable. They draft and send reminders in your voice, read and classify customer replies, log promises to pay, and surface only the exceptions that need a human.
- **Does Bump replace my accounting software?** No. Bump works alongside your accounting software, QuickBooks, Xero or Zoho Books, handling invoice management and collections while your books stay your books.
- **What controls do I have over what Bump sends?** Every reminder can require your approval before it goes out, you set the tone and timing guardrails, and there's an audit trail of every message. Bump only ever works within your rules.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 0 | |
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

_Next: read full Q&A with `python3 qa_fetch.py bump` then `python3 qa_scan.py bump`._
