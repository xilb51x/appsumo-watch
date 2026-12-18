# Billbooks  
https://appsumo.com/products/billbooks/

**Why in this batch:** price $59.0 -> $69.0; Plus price $53.1 -> $62.1; end date 2026-12-17T18:00:00Z -> None; tiers [['Basic', 59.0], ['Standard', 118.0]] -> [['1 Code', 69.0], ['2 Codes', 138.0]]  
**Fetched:** 2026-12-18T06:31:56-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $69.0 (Plus price on listing: $62.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 2
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 6; buyers 21
- Vendor founded: 2010-08-31; dates {'start_date': '2026-12-17T12:00:00-06:00', 'end_date': None, 'schema_end_date': '2027-12-18T05:31:15.671552-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $69.0 (Lifetime Deal): Users: 2; Clients: 100; Items: 650; Projects: 50; Invoices & estimates: Unlimited
- **2 Codes** $138.0 (Lifetime Deal): Users: 5; Clients: 500; Items: 1,000; Projects: 500; Invoices & estimates: Unlimited

### Pre-fill: overlap and gap
- AppSumo subcategory `invoicing` -> capability pool `bookkeeping` (capability-pools.md section 15)
- Owned tools in that pool (capabilities.csv): Smart Clerk [High] License Tier 3 x1; Tabby [High] License Tier 3 x1; MarkupGo [High] Plan 3 (Code-based x3 -> 3 Codes)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/zapier but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/5 entry-tier items are No/0. Key: Users: 2; Clients: 100; Items: 650; Projects: 50
- Vendor health: **2** - 0 reviews; founded 2010-08
- Price/budget fit: **2** - Entry $69 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Is there really a free trial?** Yes. Every Billbooks plan starts with a 30-day free trial, and you do not need a credit card to begin.
- **How is Billbooks different from other invoicing deals?** Billbooks is built around getting quotes and invoices sent, signed and paid, rather than around bookkeeping. Both tiers include quotes your client signs online, proforma invoices and credit notes, automatic follow-ups on unanswered quotes and overdue invoices, a scheduler that turns Google Calendar 
- **What is the difference between Basic and Standard?** Both tiers include every core feature: unlimited invoices and estimates, recurring billing, Pay Now links, reminders, items, expenses, projects and reports. Standard raises the limits to 5 users, 500 clients, 1,000 items and 500 projects.
- **How does the client limit work?** Basic holds 100 client records and Standard holds 500, for one business. Every record counts, including inactive and archived ones, and deleting a client frees the slot. The deal fits businesses that bill a steady set of repeat clients. If you take hundreds of new one-off customers a year, such as c
- **Can I bring my data from another invoicing app?** Yes, from five: Harvest, Zoho Books, FreshBooks, QuickBooks Online and Wave. Connect your account, review a preview of everything that will come across, and the import runs in the background. What comes across depends on the source: clients, invoices and payments from all five, plus items, credit no
- **Can my clients pay online?** Yes. Add a Pay Now link to any invoice and clients can pay through Stripe, PayPal, Braintree, Authorize.Net or ACH. You get an alert the moment they open or pay it.

### Top Q&A
- 2026-12-16 **How do you compare to the Sphere deal?** 
  - founder: There are a few macro and mirco feature differences within modules and UI/UX as I can compare head to head. Billbooks Differenciators: - Projects - Scheduler (ability to sync events with cals and send invoices automatically) - Credit Notes - Time Tracking - Digital Signatures - QR Code payments - Email templates - Auto followups on quotes and invoi
- 2026-12-10 **AI/MCP Connector?** Do you have an MCP connector for Claude/Grokbot?
  - founder: No we dont intend to have an MCP connector anytime soon.
- 2026-12-11 **Template Customization and Limits** Love the concept of this. Looks almost like a no-brainer, but would like clarification on two things: 1) Invoice & Quote Templates: Is it possible to upload our own template? Or to fully customize the one on your site by reformatting and changing the
  - founder: Thank you for the feedback. 1. Are you able to send us through your expectations and we can see what we can do to help. 2. Unlimited clients are only in the professional plan outside appsumo. You can very well upgrade it later on. More the clients, more is the data generated for us to store it, secure it and manage it. Hope that helps. Let me know 
- 2026-11-23 **Features** Do both the Basic and Standard plans include all features listed under Invoices & Quotes, Items & Expenses, and Projects & Reports? Could you outline any differences in features or limits that may not be detailed? For each plan, could you also confir
  - founder: yes basic and standard include all features. The difference is only in the quantity of items, expenses and clients. You can check the price comparision here billbooks.com/pricing. - Custom payment domain: You may set it up at your end by simply redirecting your custom domain to app.billbooks.com. - Custom SMTP: we are currently working on this feat
- 2026-11-23 **Security** Hi Billbooks team, could you confirm what’s available today on AppSumo Basic and Standard? 1. Can owners enforce MFA for all users? How is MFA protected during account recovery? 2. Can invoice links require recipient verification, expire or be revoke
  - founder: Hi, Thanks for the detailed and thoughtful questions. Straight answers below, and where something is rolling out this week. Account access / MFA Account access / MFA This week we are adding true multi-factor authentication. Owners will be able to require MFA for all users on the account. Each user enrolls by scanning a QR code with any authenticato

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
| Price/budget fit | 10 | 2 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py billbooks` then `python3 qa_scan.py billbooks`._
