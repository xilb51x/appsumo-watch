# Adslysuite  
https://appsumo.com/products/adslysuite/

**Why in this batch:** RADAR (labs); price $79.0 -> $49.0; Plus price $71.1 -> $44.1; tiers [['License Tier 1', 79.0], ['License Tier 2', 179.0], ['License Tier 3', 349.0]] -> [['License Tier 1', 49.0], ['License Tier 2', 79.0], ['License Tier 3', 179.0]]  
**Fetched:** 2026-12-04T06:31:23-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: License Tier 1 at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 1
- Vendor founded: 2026-08-10; dates {'start_date': '2026-11-30T14:14:42.157170-06:00', 'end_date': None, 'schema_end_date': '2027-12-04T04:37:27.527419-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **License Tier 1** $49.0 (Lifetime Deal): Ad accounts: 4; Acts on its own: Protect; Seats: 1; Workspaces: 1; Forecasting: No
- **License Tier 2** $79.0 (Lifetime Deal): Ad accounts: 8; Acts on its own: All modes; Seats: 10; Workspaces: 10; Forecasting: No
- **License Tier 3** $179.0 (Lifetime Deal): Ad accounts: 20; Acts on its own: All modes; Seats: Unlimited; Workspaces: Unlimited; Forecasting: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `paid-ads-retargeting` -> capability pool `ads_mgmt` (capability-pools.md section 18)
- Owned tools in that pool (capabilities.csv): Adsby [Low] License Tier 1 x1; Adscook [Low] License Tier 2 x1; Fraud Blocker [Low] License Tier 3 x1; SpeedPPC [Low] License Tier 1 x1

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api but the entry-tier list does not confirm it (unverified)
- Real limits: **4** - 1/5 entry-tier items are No/0. Key: Ad accounts: 4; Acts on its own: Protect; Seats: 1; Workspaces: 1
- Vendor health: **0** - 0 reviews; founded 2026-08
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Will it spend my budget without asking?** Never upward. Protect can only pause and trim, and on every tier it may do that on its own if you allow it. Raising a budget or moving money between channels needs Tier 2 or 3, and even then every action clears 16 guardrails first. Anything your tier does not cover waits for your approval.
- **What does every tier include?** Every tier includes AI ad copy, existing campaign optimization, publishing to 7 ad platforms with a real editor for each, a full campaign plan from one brief, hourly checks for rejected ads, stalled delivery, runaway spend and broken tracking, editing live campaigns (budget, targeting, Replace ad), 
- **What is the ledger, exactly?** The action ledger records every proposal, approval, and edit the agent makes, so you can always see what changed and why.
- **Which platforms do you support?** Google Ads, Meta, LinkedIn, Snapchat, Pinterest, Reddit, and OpenAI Ads, on every tier.
- **What does it actually catch?** Four silent failures checked hourly: ads rejected by the platform, campaigns that stopped delivering, budgets that ran away overnight, and tracking tags that got deleted.
- **Does this replace my agency?** It replaces the separate tools a team running multi-platform ads usually pays for (copywriting, reporting, budget automation), not the strategic judgment of an agency.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 2 | |
| Real limits | 10 | 4 | |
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

_Next: read full Q&A with `python3 qa_fetch.py adslysuite` then `python3 qa_scan.py adslysuite`._
