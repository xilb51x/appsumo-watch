# SCIF  
https://appsumo.com/products/scif/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-19T06:32:42-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Lifetime at $24.99 (Plus price on listing: $22.49)
- Refund window: 60 days; redeem within: 60 days; max stack: 1
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 1
- Vendor founded: 2026-09-04; dates {'start_date': '2026-12-18T12:06:26.125011-06:00', 'end_date': None, 'schema_end_date': '2027-12-19T05:00:36.975910-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Lifetime** $24.99 (Lifetime Deal): Decisions per month: 1,000; Decisions per hour: 60; Sealed decisions: Yes; Image storage per month: 2 GB; Future Pro updates: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `workflow-automation` -> capability pool `automation_glue` (capability-pools.md section 20)
- Owned tools in that pool (capabilities.csv): Activepieces [Med] License Tier 3 x1; ZeroWork [Med (High once hosted)] License Tier 3 x1; Twidget.io [Med] Business Plan (Code-based x3 -> 3 Codes); Toone [unrated] Toone Pro lifetime; AnyOAuth [unrated] Agency lifetime (3 codes)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/mcp but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/5 entry-tier items are No/0. Key: Decisions per month: 1,000; Decisions per hour: 60; Image storage per month: 2 GB
- Vendor health: **0** - 0 reviews; founded 2026-09
- Price/budget fit: **4** - Entry $24.99 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What is an automation?** A tool or script that sends you decisions: an AI agent, a scheduled job, or a script you wrote. SCIF is the inbox, and the automation does the work and acts on your answer.
- **Which tools work today?** Claude Code works today: add SCIF as an MCP server with an API key. Any other tool that speaks MCP can connect the same way, and your own scripts can use SCIF's public protocol over HTTPS from any language.
- **Does SCIF run my actions?** No. SCIF shows you the options and hands your answer back to the automation that asked, and your automation carries out the option you picked.
- **How do I connect an automation?** In the app, open Settings > Automations > Connect an automation and give the automation the API key it shows. Then pair the automation's sealing key under Settings > Automations > Sealed content by comparing its fingerprint.
- **What does SCIF store, and for how long?** Each decision as your automation sent it, and your answer, with the briefing, options and answers encrypted. Thirty days after a decision closes, SCIF clears its content and images and keeps only a short record of which option was picked and when.
- **What does a SCIF notification show?** Only "A decision is waiting for you." Nothing from the decision reaches your lock screen, so you open the app to read it.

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
| Price/budget fit | 10 | 4 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py scif` then `python3 qa_scan.py scif`._
