# Billbooks  
https://appsumo.com/products/billbooks/

**Why in this batch:** end date None -> 2026-12-17T18:00:00Z; now ENDING SOON  
**Fetched:** 2026-12-10T12:10:35-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Basic at $59.0 (Plus price on listing: $53.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 2
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 3; buyers 12
- Vendor founded: 2010-08-31; dates {'start_date': '2026-11-04T08:03:27-06:00', 'end_date': '2026-12-17T12:00:00-06:00', 'schema_end_date': None, 'timer_reason': {'reason': 'Price increase', 'messaging': {'extra_large': 'Price increases in', 'large': 'Price increases in', 'medium': 'Price increases in', 'small': 'Price increases in', 'info_tip': 'Grab this exclusive deal before the price increases!'}, 'sale_ends_at': None}, 'timer_end_date': None}; ending soon: True
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Basic** $59.0 (Lifetime Deal): Users: 2; Clients: 100; Items: 650; Projects: 50; Invoices & estimates: Unlimited
- **Standard** $118.0 (Lifetime Deal): Users: 5; Clients: 500; Items: 1,000; Projects: 500; Invoices & estimates: Unlimited

### Pre-fill: overlap and gap
- AppSumo subcategory `invoicing` -> capability pool `bookkeeping` (capability-pools.md section 15)
- Owned tools in that pool (capabilities.csv): Smart Clerk [High] License Tier 3 x1; Tabby [High] License Tier 3 x1; MarkupGo [High] Plan 3 (Code-based x3 -> 3 Codes)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions zapier but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/5 entry-tier items are No/0. Key: Users: 2; Clients: 100; Items: 650; Projects: 50
- Vendor health: **2** - 0 reviews; founded 2010-08
- Price/budget fit: **3** - Entry $59 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Is there really a free trial?** Yes. Every Billbooks plan starts with a 30-day free trial, and you do not need a credit card to begin.
- **What is the difference between Basic and Standard?** Both tiers include every core feature: unlimited invoices and estimates, recurring billing, Pay Now links, reminders, items, expenses, projects and reports. Standard raises the limits to 5 users, 500 clients, 1,000 items and 500 projects.
- **Can I move my data over from Harvest?** Yes. Connect Harvest with a read token and Billbooks imports your clients, contacts, projects, expenses, time entries and invoices. You see a preview before anything is written, and one button undoes the whole import. It is a one-off migration, not a live sync.
- **Can my clients pay online?** Yes. Add a Pay Now link to any invoice and clients can pay through Stripe, PayPal, Braintree, Authorize.Net or ACH. You get an alert the moment they open or pay it.
- **Can I use it on my phone?** Billbooks has iOS and Android apps, so you can invoice from a job site, a cafe, or anywhere. Everything syncs instantly with the web app.
- **How much does this deal cost?** One code is $59 and unlocks Lifetime Basic. Stack a second code ($118 total) to unlock Lifetime Standard. Both are one-time payments with lifetime access.

### Top Q&A
- 2026-11-23 **Security** Hi Billbooks team, could you confirm what’s available today on AppSumo Basic and Standard? 1. Can owners enforce MFA for all users? How is MFA protected during account recovery? 2. Can invoice links require recipient verification, expire or be revoke
  - founder: Hi, Thanks for the detailed and thoughtful questions. Straight answers below, and where something is rolling out this week. Account access / MFA Account access / MFA This week we are adding true multi-factor authentication. Owners will be able to require MFA for all users on the account. Each user enrolls by scanning a QR code with any authenticato
- 2026-11-23 **Features** Do both the Basic and Standard plans include all features listed under Invoices & Quotes, Items & Expenses, and Projects & Reports? Could you outline any differences in features or limits that may not be detailed? For each plan, could you also confir
  - founder: yes basic and standard include all features. The difference is only in the quantity of items, expenses and clients. You can check the price comparision here billbooks.com/pricing. - Custom payment domain: You may set it up at your end by simply redirecting your custom domain to app.billbooks.com. - Custom SMTP: we are currently working on this feat
- 2026-11-20 **Am i seeing the limits right?** I've got a locksmith mate. or two Sounds like he's in need of something like this, but I think he'd burn through the 500 clients customers, maybe within several months with lockouts being different people all the time. So, I'm assuming the limits her
  - founder: Hi, yes there would be a limit of 500 clients if you sign up via appsumo. but he may surely give it a go and see if he likes the system feature, user experience and support. if he wishes to convert a higher plan several months down the line, then he can take an informed decision which he will not repent.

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

_Next: read full Q&A with `python3 qa_fetch.py billbooks` then `python3 qa_scan.py billbooks`._
