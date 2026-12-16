# SendPlenty  
https://appsumo.com/products/sendplenty/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-16T15:24:04-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: License Tier 1 at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-12-09; dates {'start_date': '2026-12-16T11:39:07.229973-06:00', 'end_date': None, 'schema_end_date': '2027-12-16T14:24:04.320413-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **License Tier 1** $49.0 (Lifetime Deal): Emails per month: 5,000; Brands: 1; Contacts: Unlimited; Teammates: Unlimited
- **License Tier 2** $99.0 (Lifetime Deal): Emails per month: 15,000; Brands: 3; Contacts: Unlimited; Teammates: Unlimited
- **License Tier 3** $199.0 (Lifetime Deal): Emails per month: 40,000; Brands: 10; Contacts: Unlimited; Teammates: Unlimited

### Pre-fill: overlap and gap
- AppSumo subcategory `email-marketing` -> capability pool `email_sending` (capability-pools.md section 6)
- Owned tools in that pool (capabilities.csv): SendFox [High] License Tier 1 x1; SendFox Tier 1 - Plus Exclusive x1

### Auto-scores (0-5)
- API/webhook/MCP in tier: **0** - No API, webhook or MCP mentioned for this deal
- Real limits: **5** - 0/4 entry-tier items are No/0. Key: Emails per month: 5,000; Brands: 1; Contacts: Unlimited; Teammates: Unlimited
- Vendor health: **0** - 0 reviews; founded 2026-12
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Is there really no contact limit?** Yes. Store as many contacts as you like on every tier; SendPlenty counts emails sent, not people stored.
- **What counts as an email?** One email delivered to one person is one email, so a campaign to 2,000 people uses 2,000 of your monthly emails. Your allowance renews every month for as long as you have the license.
- **What happens if I run out of emails mid-month?** SendPlenty warns you before you send a campaign that will not fit, and the allowance renews at the start of the next month.
- **Can I email a list I bought?** No. SendPlenty is for people who asked to hear from you, and accounts whose campaigns draw high bounce or complaint rates are paused.
- **How do I move from Mailchimp, Brevo or MailerLite?** Export your contacts as a spreadsheet and upload it to a Smart List, including your unsubscribed contacts so nobody who opted out hears from you again.
- **Can I send from my own domain?** Yes. Add the DNS records SendPlenty shows you, and your campaigns go out from an address like news@yourbusiness.com.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 0 | |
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

_Next: read full Q&A with `python3 qa_fetch.py sendplenty` then `python3 qa_scan.py sendplenty`._
