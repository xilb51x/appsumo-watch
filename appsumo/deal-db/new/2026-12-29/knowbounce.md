# KnowBounce  
https://appsumo.com/products/knowbounce/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-29T06:32:16-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Tier 1 at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-12-01; dates {'start_date': '2026-12-28T15:41:44.413050-06:00', 'end_date': None, 'schema_end_date': '2027-12-29T05:28:24.184293-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Tier 1** $49.0 (Lifetime Deal): Credits every month: 5,000
- **Tier 2** $98.0 (Lifetime Deal): Credits every month: 15,000
- **Tier 3** $147.0 (Lifetime Deal): Credits every month: 30,000

### Pre-fill: overlap and gap
- AppSumo subcategory `email-inbox-management` -> capability pool `email_aliases` (capability-pools.md section 7)
- Owned tools in that pool (capabilities.csv): ProxiedMail [Med] Code-based x1 -> Plus Plan; Shroud.email [Med] Code-based x1; Mutant Mail [Low] Code-based x2; Paced Email [Low] Code-based x1 -> Single

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/1 entry-tier items are No/0. Key: Credits every month: 5,000
- Vendor health: **0** - 0 reviews; founded 2026-12
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **How accurate is KnowBounce?** KnowBounce matched 98% accuracy against a leading verification service across 4,600+ B2B addresses, with less than 2% of results coming back unknown.
- **How does KnowBounce handle catch-all domains?** When a catch-all address matches the format of mailboxes already proven on that domain, KnowBounce marks it Likely valid with a confidence score. The rest stay marked Catch-all, so nothing is silently guessed.
- **What result labels will I see?** Each row comes back labeled Valid, Likely valid, Catch-all, Invalid, Unknown, or Disposable, each with a confidence score.
- **Do credits expire?** Credits bought on the KnowBounce website never expire. AppSumo plan credits arrive every month and are used before any bought credits; unused plan credits do not carry over. Addresses with an invalid format are never charged.
- **How do you reduce unknown results?** Greylisting and temporary throttles are retried automatically for up to 45 minutes, which significantly reduces the number of rows that come back unknown.
- **Can I use KnowBounce without a credit card?** Yes, you get 10 free credits to try KnowBounce on your own list with no card required.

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

_Next: read full Q&A with `python3 qa_fetch.py knowbounce` then `python3 qa_scan.py knowbounce`._
