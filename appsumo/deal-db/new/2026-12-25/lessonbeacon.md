# LessonBeacon  
https://appsumo.com/products/lessonbeacon/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-25T06:31:51-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Tier 1 at $59.0 (Plus price on listing: $53.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 1
- Vendor founded: 2026-12-22; dates {'start_date': '2026-12-24T13:03:57.617935-06:00', 'end_date': None, 'schema_end_date': '2027-12-25T05:30:17.944865-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Tier 1** $59.0 (Lifetime Deal): Teachers: 1; Active students: 60
- **Tier 2** $119.0 (Lifetime Deal): Teachers: 5; Active students: 250
- **Tier 3** $199.0 (Lifetime Deal): Teachers: 15; Active students: Unlimited

### Pre-fill: overlap and gap
- AppSumo subcategory `scheduling-bookings` -> capability pool `scheduling` (capability-pools.md section 21)
- Owned tools in that pool (capabilities.csv): Sidekick Ai [Low] Code-based x1 -> 1 Code

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions make but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/2 entry-tier items are No/0. Key: Teachers: 1; Active students: 60
- Vendor health: **0** - 0 reviews; founded 2026-12
- Price/budget fit: **3** - Entry $59 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Do families need an account?** No. Each family gets a private link to their own page. No passwords to remember.
- **Does LessonBeacon take payments?** No. Families pay you directly through your own Stripe Payment Link, e-Transfer, cash or cheque. You mark invoices paid or part paid.
- **How do make-up credits work?** When a family cancels at least the hours ahead you choose, or a teacher cancels, the student gets a credit. Families book a make-up in their teacher's open hours.
- **Can I bill per term instead of monthly?** Yes. Choose monthly or per term, and per-lesson or flat tuition pricing.
- **Can I stack codes?** 1 code per account, no stacking. Pick the tier that fits.
- **What is the refund policy?** AppSumo's standard refund policy applies (handled by AppSumo).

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

_Next: read full Q&A with `python3 qa_fetch.py lessonbeacon` then `python3 qa_scan.py lessonbeacon`._
