# NexaPilot  
https://appsumo.com/products/nexapilot/

**Why in this batch:** RADAR (labs); price $59.0 -> $29.0; Plus price $53.1 -> $26.1; tiers [['License Tier 1', 59.0], ['License Tier 2', 119.0], ['License Tier 3', 199.0]] -> [['License Tier 1', 29.0], ['License Tier 2', 119.0], ['License Tier 3', 199.0]]  
**Fetched:** 2026-12-16T00:09:10-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: License Tier 1 at $29.0 (Plus price on listing: $26.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 1; buyers 0
- Vendor founded: 2026-09-26; dates {'start_date': '2026-11-30T05:51:20.772051-06:00', 'end_date': None, 'schema_end_date': '2027-12-15T23:09:09.446916-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **License Tier 1** $29.0 (Lifetime Deal): Users: 1; Active invoices: 100; AI drafts per month: 50; Team roles & tasks: No; REST API & webhooks: No; Priority email support: No
- **License Tier 2** $119.0 (Lifetime Deal): Users: 5; Active invoices: 1,000; AI drafts per month: 500; Team roles & tasks: Yes; REST API & webhooks: No; Priority email support: No
- **License Tier 3** $199.0 (Lifetime Deal): Users: 15; Active invoices: 5,000; AI drafts per month: 2,000; Team roles & tasks: Yes; REST API & webhooks: Yes; Priority email support: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `accounting` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **1** - Entry tier says: REST API & webhooks: No
- Real limits: **3** - 3/6 entry-tier items are No/0. Key: Users: 1; Active invoices: 100; AI drafts per month: 50; Team roles & tasks: No
- Vendor health: **0** - 0 reviews; founded 2026-09
- Price/budget fit: **4** - Entry $29 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What is NexaPilot?** NexaPilot is accounts-receivable software for small and growing businesses. It tracks invoices and payments, ranks overdue invoices by an explainable priority score, records customers' payment promises and drafts payment-reminder messages with AI, so you get paid faster with less chasing.
- **Does NexaPilot send messages to my customers automatically?** Only if you switch it on. By default the AI writes a draft and you review it; a reminder is emailed only when you click Send now or schedule it. You can turn on an automatic reminder sequence, and every reminder is skipped if the invoice has been paid, disputed or paused.
- **Can the AI make up amounts or dates?** The assistant only receives the real facts of the invoice: amount, balance, due date and recorded promises, and is instructed never to invent figures. You always see and can edit the draft before using it.
- **How is the Recovery Priority Score calculated?** It's a transparent rule set: days overdue, the size of the balance, missed promises and how recently you followed up. Every score shows its breakdown.
- **Which currencies and languages are supported?** NexaPilot supports 17 major currencies including USD, EUR, GBP, TRY, INR, AUD, CAD, and more—tracked and shown separately per currency. You can import invoices via TallyPrime CSV/Excel export alongside live QuickBooks Online, Xero, and Stripe integrations. AI reminder drafts and sequences are availa
- **Is my data separated from other businesses?** Yes. Every workspace is isolated with row-level security in the database, so members of one workspace can never read another's customers, invoices or payments.

### Top Q&A
- 2026-11-30 **TallyPrime Integration, INR Support and Automated Payment Follow-ups for Indian Businesses** Hi Team, We are a medical device distributor in India using TallyPrime Gold. Interested in NexaPilot for outstanding payment management. Kindly clarify: 1. Does NexaPilot support INR? 2. Can TallyPrime be integrated via API, webhooks or Pabbly Connec
  - founder: Hi! Thanks for your detailed questions — great to hear you're evaluating NexaPilot for your medical device distribution business in India. Here are the exact answers to each point: INR Support: Yes! NexaPilot fully supports INR (₹) alongside USD, EUR, GBP, AUD, CAD, and other major currencies, with per-currency aging and reporting. TallyPrime via A

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 1 | |
| Real limits | 10 | 3 | |
| Vendor health | 10 | 0 | |
| Passive fit | 15 |  | |
| Bots that would use it | 5 |  | |
| Side-hustle angle | 5 |  | |
| Price/budget fit | 10 | 4 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py nexapilot` then `python3 qa_scan.py nexapilot`._
