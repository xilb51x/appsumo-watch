# ColdVerify  
https://appsumo.com/products/coldverify/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-22T06:31:48-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: License Tier 1 at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 4
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-12-01; dates {'start_date': '2026-12-21T10:14:36.354141-06:00', 'end_date': None, 'schema_end_date': '2027-12-22T05:31:47.512270-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **License Tier 1** $49.0 (Lifetime Deal): Monthly credits: 1,500; Lifetime bonus credits: 10,000; Max rows per CSV: 15,000; Active batch jobs: 1; Developer REST API: ✗; Extra pack discount: ✗
- **License Tier 2** $129.0 (Lifetime Deal): Monthly credits: 7,500; Lifetime bonus credits: 25,000; Max rows per CSV: 50,000; Active batch jobs: 2; Developer REST API: 2 API keys; Extra pack discount: ✗
- **License Tier 3** $259.0 (Lifetime Deal): Monthly credits: 20,000; Lifetime bonus credits: 60,000; Max rows per CSV: 100,000; Active batch jobs: 3; Developer REST API: 5 API keys; Extra pack discount: 15% off for life
- **License Tier 4** $389.0 (Lifetime Deal): Monthly credits: 40,000; Lifetime bonus credits: 120,000; Max rows per CSV: 100,000; Active batch jobs: 5; Developer REST API: 10 API keys; Extra pack discount: 15% off for life

### Pre-fill: overlap and gap
- AppSumo subcategory `cold-email` -> capability pool `email_sending` (capability-pools.md section 6)
- Owned tools in that pool (capabilities.csv): SendFox [High] License Tier 1 x1; SendFox Tier 1 - Plus Exclusive x1

### Auto-scores (0-5)
- API/webhook/MCP in tier: **5** - Entry tier lists: Developer REST API: ✗
- Real limits: **5** - 0/6 entry-tier items are No/0. Key: Monthly credits: 1,500; Lifetime bonus credits: 10,000; Max rows per CSV: 15,000; Active batch jobs: 1
- Vendor health: **0** - 0 reviews; founded 2026-12
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **How many rows can I upload in a single CSV file on each tier?** License Tier 1 supports up to 15,000 rows per CSV upload with 1 active batch at a time, License Tier 2 supports up to 50,000 rows per CSV upload with up to 2 concurrent active batches, License Tier 3 unlocks up to 100,000 rows per CSV with up to 3 concurrent active batches, and License Tier 4 unlock
- **Which credits get used first: my monthly allowance or my lifetime bonus credits?** Your monthly refreshing credits always spend first. Your lifetime bonus credits (and any extra credit packs you buy later) are only used if you go past your monthly allowance, and unused bonus credits never expire.
- **Do unknown or inconclusive results cost credits?** No. You spend 1 credit only when an email resolves to deliverable (including verified catch-alls) or undeliverable. Whenever a mail server is temporarily unreachable, inconclusive, or unresolved risky, ColdVerify automatically refunds that credit straight back to the exact balance it came from. Dupl
- **Do unused monthly credits roll over?** Your monthly allowance resets to your full plan amount (1,500, 7,500, 20,000, or 40,000 credits) every 30 days from activation and does not accumulate, while your 10,000, 25,000, 60,000, or 120,000 lifetime bonus credits never expire.
- **Does ColdVerify send an email to the recipient when verifying?** Never. ColdVerify checks whether an inbox can receive mail without sending any email message to your prospects.
- **What is the difference between Quick Mode and Deep Mode?** Quick Mode runs instant syntax, DNS/MX, disposable, role-account, and standard inbox reachability checks for fast everyday hygiene and real-time signup checks. Deep Mode adds deep verification for catch-all B2B domains so you can recover safe contacts before launching outreach.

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
| Price/budget fit | 10 | 3 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py coldverify` then `python3 qa_scan.py coldverify`._
