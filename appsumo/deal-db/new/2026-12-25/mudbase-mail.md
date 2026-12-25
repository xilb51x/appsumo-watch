# Mail by Mudbase  
https://appsumo.com/products/mudbase-mail/

**Why in this batch:** RADAR (labs); rating None -> 5  
**Fetched:** 2026-12-25T06:31:54-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Starter at $59.0 (Plus price on listing: $53.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: 5.00 from 1 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 1}; questions 1; buyers 1
- Vendor founded: 2026-11-04; dates {'start_date': '2026-12-11T02:22:45.870709-06:00', 'end_date': None, 'schema_end_date': '2027-12-25T05:31:53.565827-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Starter** $59.0 (Lifetime Deal): Contacts: ✓; Emails/month: 5,000; Sending domains: 1; Team seats: 2
- **Growth** $129.0 (Lifetime Deal): Contacts: ✓; Emails/month: 20,000; Sending domains: 3; Team seats: 5
- **Pro** $249.0 (Lifetime Deal): Contacts: 30,000; Emails/month: 60,000; Sending domains: 10; Team seats: 15

### Pre-fill: overlap and gap
- AppSumo subcategory `email-marketing` -> capability pool `email_sending` (capability-pools.md section 6)
- Owned tools in that pool (capabilities.csv): SendFox [High] License Tier 1 x1; SendFox Tier 1 - Plus Exclusive x1

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/mcp/webhook but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/4 entry-tier items are No/0. Key: Contacts: ✓; Emails/month: 5,000; Sending domains: 1; Team seats: 2
- Vendor health: **0** - 1 reviews, 5.00 avg; founded 2026-11
- Price/budget fit: **3** - Entry $59 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Can I import a list I bought or scraped?** No. Every import asks where the people came from and for a signed statement that they agreed to hear from you. Mudbase Mail is for people who asked first.
- **Why are opens called estimates?** Some mail apps load images on their own, which counts as an open even if nobody read the email. Opens are labelled as estimates; clicks are a firmer sign of interest.
- **What happens when I reach my monthly allowance?** Sending pauses until next month or until you change plan. There are no overage charges.
- **What do I need before my first campaign?** Your business details and postal address, a sending domain with its DNS records, a list, and a template. During the trial, sending needs manual approval before the first campaign.
- **Can I reply to replies inside Mail?** You can read replies to your campaigns in Mail. To answer, reply from your own mailbox.
- **What happens to unsubscribed or complained contacts?** Addresses that unsubscribed or complained never come back in, even on a new import.

### Top Q&A
- 2026-12-19 **How does domain setup go for businesses whose email already runs through local providers?** The one-payment angle makes sense for agencies managing client lists without paying per subscriber. When a small business in Brazil uses a local host or provider for their existing mail on the same domain, verifying and sending from that domain can g
  - founder: Good question, and it's a really common setup. You don't have to move their inbox at all. Their normal email stays with the local provider, and Mudbase Mail only needs a few DNS records added to send from the domain: SPF, DKIM, DMARC and a return-path CNAME. For agencies, we recommend a sending subdomain like news.clientdomain.com. That keeps marke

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

_Next: read full Q&A with `python3 qa_fetch.py mudbase-mail` then `python3 qa_scan.py mudbase-mail`._
