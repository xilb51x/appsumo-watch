# DMARC Engine  
https://appsumo.com/products/dmarc-engine/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-06T06:31:24-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Solo at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2012-11-27; dates {'start_date': '2026-12-05T17:06:38.296592-06:00', 'end_date': None, 'schema_end_date': '2027-12-06T05:28:34.446016-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Solo** $49.0 (Lifetime Deal): Domains: 3; Team members: 2; Report history: 180 days; Emails monitored a month: 100,000
- **Studio** $129.0 (Lifetime Deal): Domains: 10; Team members: 5; Report history: 365 days; Emails monitored a month: 500,000
- **Agency** $249.0 (Lifetime Deal): Domains: 25; Team members: 15; Report history: 365 days; Emails monitored a month: 1,500,000

### Pre-fill: overlap and gap
- AppSumo subcategory `email-marketing` -> capability pool `email_sending` (capability-pools.md section 6)
- Owned tools in that pool (capabilities.csv): SendFox [High] License Tier 1 x1; SendFox Tier 1 - Plus Exclusive x1

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/make but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/4 entry-tier items are No/0. Key: Domains: 3; Team members: 2; Report history: 180 days; Emails monitored a month: 100,000
- Vendor health: **2** - 0 reviews; founded 2012-11
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Is this really lifetime access?** Yes. Pay once and keep your plan, with all future updates to it, for as long as DMARC Engine runs.
- **Do you host my DNS records?** No, hosted DNS records are not part of this deal. You publish your own records, and each domain's set-up guide gives you the exact values to copy.
- **How long until I see data?** Reports start arriving 24 to 72 hours after your DMARC record goes live, from every major mailbox provider.
- **Can I use it for my clients' domains?** Yes. Each domain counts towards your plan's limit, team members can share the work, and you can move up a tier while the deal is on sale.
- **Does this help with the Gmail and Yahoo sender rules?** Yes. Both require bulk senders to publish DMARC with aligned SPF or DKIM, and DMARC Engine shows which of your senders pass and which need fixing.
- **Will this change my email?** Monitoring changes nothing. You choose when to tighten your policy, and the guided path tells you when that is safe.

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

_Next: read full Q&A with `python3 qa_fetch.py dmarc-engine` then `python3 qa_scan.py dmarc-engine`._
