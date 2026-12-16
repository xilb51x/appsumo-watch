# Impri  
https://appsumo.com/products/impri/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-16T00:08:57-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Tier 1 at $39.0 (Plus price on listing: $35.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-07-10; dates {'start_date': '2026-12-15T08:54:10.303183-06:00', 'end_date': None, 'schema_end_date': '2027-12-15T23:08:56.741285-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Tier 1** $39.0 (Lifetime Deal): Approvals per month: 1,000; Active watchers: 10; Minimum watcher interval: 5 min
- **Tier 2** $79.0 (Lifetime Deal): Approvals per month: 3,000; Active watchers: 25; Minimum watcher interval: 5 min
- **Tier 3** $149.0 (Lifetime Deal): Approvals per month: 10,000; Active watchers: 50; Minimum watcher interval: 1 min

### Pre-fill: overlap and gap
- AppSumo subcategory `apis-integrations` -> capability pool `automation_glue` (capability-pools.md section 20)
- Owned tools in that pool (capabilities.csv): Activepieces [Med] License Tier 3 x1; ZeroWork [Med (High once hosted)] License Tier 3 x1; Twidget.io [Med] Business Plan (Code-based x3 -> 3 Codes)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/mcp/webhook/n8n but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/3 entry-tier items are No/0. Key: Approvals per month: 1,000; Active watchers: 10; Minimum watcher interval: 5 min
- Vendor health: **0** - 0 reviews; founded 2026-07
- Price/budget fit: **3** - Entry $39 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **How are approvals counted toward my monthly quota?** An approval counts as a decision, approved or rejected, made in the current calendar month (UTC), not every action your agent submits. Actions that expire without a decision don't count.
- **What happens if I hit my plan's approval or watcher limit?** The API returns 402 Payment Required when you try to create something new, but deciding on already-pending actions is never blocked. A watcher that finds a match while your quota is full holds it and retries until the quota frees up.
- **Can I self-host Impri instead of using the hosted cloud?** Yes. The full core is MIT-licensed and free to self-host with no watcher limit, no approval quota, and no telemetry. Run it with docker compose up and it exposes the same API surface as the hosted cloud.
- **How do I add human approval to my AI agent?** Your agent POSTs an action with a preview to the Impri API. A human approves or rejects it from Slack, Discord, Telegram, or the web inbox on any device, and can edit the draft in the inbox first. The decision comes back via webhook or polling, and your agent executes only the approved version.
- **Is Impri safe by default if nobody reviews an action in time?** Yes, it is fail-closed. Pending and expired actions never execute; the code path that sends an email or issues a refund stays unreachable until an explicit human approve comes back.
- **Can a reviewer edit an action before approving it?** Yes. A reviewer can edit the draft in the web inbox before approving. Your agent receives the edited version plus a diff against the original, so it executes exactly what was approved.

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

_Next: read full Q&A with `python3 qa_fetch.py impri` then `python3 qa_scan.py impri`._
