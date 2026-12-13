# TrailNudge  
https://appsumo.com/products/trailnudge/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-12T22:05:36-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: License Tier 1 at $89.0 (Plus price on listing: $80.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-11-14; dates {'start_date': '2026-12-12T15:21:34.680879-06:00', 'end_date': None, 'schema_end_date': '2027-12-12T21:04:55.042009-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **License Tier 1** $89.0 (Lifetime Deal): Sites: 1; Agent credits a month: 110; Monthly active end users: 500; Self-hosting: No end-user limit; Flow views a month: 1,500; Survey answers a month: 300; API and MCP calls a month: 1,000; Help-page views a month: 1,000; Dashboard requests: 4,500 a month; Flows per site: Up to 50 published; A/B tests and holdouts: Up to 5 versions a test; Extra languages: 12; Teammates: Unlimited; Credit packs: Available
- **License Tier 2** $179.0 (Lifetime Deal): Sites: 3; Agent credits a month: 240; Monthly active end users: 1,000; Self-hosting: No end-user limit; Flow views a month: 3,000; Survey answers a month: 600; API and MCP calls a month: 3,000; Help-page views a month: 2,000; Dashboard requests: 8,000 a month; Flows per site: Up to 50 published; A/B tests and holdouts: Up to 5 versions a test; Extra languages: 12; Teammates: Unlimited; Credit packs: Available
- **License Tier 3** $319.0 (Lifetime Deal): Sites: 5; Agent credits a month: 300; Monthly active end users: 2,000; Self-hosting: No end-user limit; Flow views a month: 6,000; Survey answers a month: 1,200; API and MCP calls a month: 10,000; Help-page views a month: 4,000; Dashboard requests: 13,500 a month; Flows per site: Up to 50 published; A/B tests and holdouts: Up to 5 versions a test; Extra languages: 12; Teammates: Unlimited; Credit packs: Available

### Pre-fill: overlap and gap
- AppSumo subcategory `customer-onboarding` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **5** - Entry tier lists: API and MCP calls a month: 1,000
- Real limits: **5** - 1/14 entry-tier items are No/0. Key: Sites: 1; Agent credits a month: 110; Monthly active end users: 500; Self-hosting: No end-user limit
- Vendor health: **0** - 0 reviews; founded 2026-11
- Price/budget fit: **2** - Entry $89 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What does lifetime access mean?** You can use TrailNudge for as long as it is offered, and your tier's monthly agent credits are guaranteed for 3 years from activation. After that you keep the app and can buy credit packs for agent work.
- **What is an agent credit?** Agents spend credits when they ask Claude Opus 5.5, and every ledger line shows what it used; Referee's test calls use plain arithmetic and spend none. Credits renew each calendar month (UTC) and unused ones do not carry over.
- **What happens when my credits run out?** Agents pause and say so until the next month or until you add a one-time credit pack, and nothing is charged automatically. Packs are spent after the monthly credits and never expire.
- **Do agents change my live tours on their own?** Only an agent you set to Autopilot; on Ask first, each change waits for your approval in the Crew ledger. Scout and Analyst only ever write drafts, which you publish yourself.
- **Does it run on my hosting or yours?** Either. On our hosting, monthly active end users (500, 1,000 or 2,000) and flow views (1,500, 3,000 or 6,000) are counted: past the users cap, new visitors see no TrailNudge flows until the 1st (UTC), visitors already counted keep working and your own site is never affected; past the month's flow vi
- **Does it slow my site?** The visitor script is under 15 KB compressed, loads asynchronously and waits for the page before fetching your tours. The larger editor downloads only when you open the builder. You can also host the script files on your own site, on any plan.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 5 | |
| Real limits | 10 | 5 | |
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

_Next: read full Q&A with `python3 qa_fetch.py trailnudge` then `python3 qa_scan.py trailnudge`._
