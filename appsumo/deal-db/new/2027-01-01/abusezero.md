# AbuseZero  
https://appsumo.com/products/abusezero/

**Why in this batch:** RADAR (labs); rating None -> 5  
**Fetched:** 2027-01-01T06:31:54-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Tier 1 at $59.0 (Plus price on listing: $53.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 5
- Rating: 5.00 from 1 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 1}; questions 0; buyers 2
- Vendor founded: 2026-04-28; dates {'start_date': '2026-12-27T09:29:01.345998-06:00', 'end_date': None, 'schema_end_date': '2028-01-01T05:30:55.977310-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Tier 1** $59.0 (Lifetime Deal): Credits (Lifetime): 6,000; Protected benefits: 2; Team seats: 2; Data retention: 90 days; Rate limits: Standard; Support: Standard
- **Tier 2** $149.0 (Lifetime Deal): Credits (Lifetime): 24,000; Protected benefits: 3; Team seats: 5; Data retention: 180 days; Rate limits: Higher; Support: Standard
- **Tier 3** $279.0 (Lifetime Deal): Credits (Lifetime): 48,000; Protected benefits: 5; Team seats: 10; Data retention: 365 days; Rate limits: Higher; Support: Priority
- **Tier 4** $399.0 (Lifetime Deal): Credits (Lifetime): 72,000; Protected benefits: 20; Team seats: 10; Data retention: 365 days; Rate limits: Highest; Support: Priority
- **Tier 5** $499.0 (Lifetime Deal): Credits (Lifetime): 108,000; Protected benefits: 50; Team seats: 10; Data retention: 365 days; Rate limits: Highest; Support: Dedicated

### Pre-fill: overlap and gap
- AppSumo subcategory `apis-integrations` -> capability pool `automation_glue` (capability-pools.md section 20)
- Owned tools in that pool (capabilities.csv): Activepieces [Med] License Tier 3 x1; ZeroWork [Med (High once hosted)] License Tier 3 x1; Twidget.io [Med] Business Plan (Code-based x3 -> 3 Codes); Toone [unrated] Toone Pro lifetime; AnyOAuth [unrated] Agency lifetime (3 codes); ClickRuntime [unrated] License Tier 1 x2 (1 activated, 1 left unactivated)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/mcp/webhook/make/n8n but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/6 entry-tier items are No/0. Key: Credits (Lifetime): 6,000; Protected benefits: 2; Team seats: 2; Data retention: 90 days
- Vendor health: **0** - 1 reviews, 5.00 avg; founded 2026-04
- Price/budget fit: **3** - Entry $59 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What exactly does AbuseZero protect?** Free trials, signup credits, free plans, introductory discounts, and other limited benefits. If an offer isn't meant to be claimed endlessly, AbuseZero helps keep it that way.
- **Does AbuseZero work without browser tracking?** Yes. AbuseZero works directly through your backend without requiring browser tracking. Optional browser intelligence adds another layer of protection when you need it.
- **Can it catch someone signing up with a different account?** Yes. A new email or account doesn't mean a clean slate. AbuseZero looks beyond signup details to uncover suspicious connections and repeat claims that ordinary checks often miss.
- **Is this just another CAPTCHA or bot detector?** No. CAPTCHAs focus on whether someone is human. AbuseZero goes further by evaluating whether someone is actually eligible to claim your trials and credits, even if they're a real person.
- **How does AI improve abuse detection?** AI-assisted risk intelligence identifies suspicious patterns that traditional checks can overlook, evaluating multiple risk factors together to expose sophisticated abuse.
- **Could genuine customers get blocked?** AbuseZero is designed to stop abuse, not genuine customers. You have full control over your protection, with customizable rules and allow & block lists.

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

_Next: read full Q&A with `python3 qa_fetch.py abusezero` then `python3 qa_scan.py abusezero`._
