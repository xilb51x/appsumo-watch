# BlurVault  
https://appsumo.com/products/blurvault/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-12T22:05:31-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: License Tier 1 at $59.0 (Plus price on listing: $53.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-11-14; dates {'start_date': '2026-12-12T14:02:22.076028-06:00', 'end_date': None, 'schema_end_date': '2027-12-12T21:04:48.691254-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **License Tier 1** $59.0 (Lifetime Deal): Users: 1; Server requests a month: 2,000 per person; Full-size exports: Unlimited
- **License Tier 2** $119.0 (Lifetime Deal): Users: 2; Server requests a month: 2,000 per person; Full-size exports: Unlimited
- **License Tier 3** $269.0 (Lifetime Deal): Users: 5; Server requests a month: 2,000 per person; Full-size exports: Unlimited

### Pre-fill: overlap and gap
- AppSumo subcategory `vpn-privacy` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/make but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/3 entry-tier items are No/0. Key: Users: 1; Server requests a month: 2,000 per person; Full-size exports: Unlimited
- Vendor health: **0** - 0 reviews; founded 2026-11
- Price/budget fit: **3** - Entry $59 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Does BlurVault upload my screenshots, photos or videos?** No. Reading text, finding faces, covering and export all run in your browser tab, and BlurVault's servers have no endpoint that accepts images or video. To check, open DevTools, pick the Network tab and cover a screenshot: you will see the page's own files and a one-time download of the text reader,
- **Will it catch everything?** No: in our own tests on made-up screens it fully covered 93% of emails, numbers and keys but only 22% of names. That is why export stays off until you tick I checked every page, and why you can draw your own boxes.
- **Why solid boxes instead of blur?** Blur over text can be reversed: in our own test, a 4-digit number under the default blur was read back 20 times out of 20. So text in screenshots is always covered with a solid box, and blur stays available for faces.
- **What is in the redaction log?** The SHA-256 of the original and the covered copy, every box with its position, reason and rule, and who ticked I checked every page and when, with each entry linked to the one before by its hash. It never contains the covered text.
- **How do the extra users on Tiers 2 and 3 work?** From your plan page you add each person by email and send them the invite link it makes; they open it while signed in to their own account and the seat becomes theirs. Removing someone ends their access and frees the seat.
- **Is anything limited?** Exports, batches, video and the redaction log are not counted, because the work runs in your browser. Each person can make up to 2,000 signed-in page loads and server requests a month; past that, pages that need our server pause until the 1st (UTC), an open editor keeps working, and nothing is lost 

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

_Next: read full Q&A with `python3 qa_fetch.py blurvault` then `python3 qa_scan.py blurvault`._
