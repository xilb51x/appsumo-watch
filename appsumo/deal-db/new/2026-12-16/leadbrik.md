# LeadBrik  
https://appsumo.com/products/leadbrik/

**Why in this batch:** RADAR (labs); price $49.0 -> $79.0; Plus price $44.1 -> $71.1; tiers [['1 Code', 49.0], ['2 Codes', 98.0], ['3 Codes', 147.0]] -> [['1 Code', 79.0], ['2 Codes', 158.0], ['3 Codes', 237.0]]  
**Fetched:** 2026-12-16T00:09:02-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $79.0 (Plus price on listing: $71.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 1; buyers 0
- Vendor founded: 2025-07-23; dates {'start_date': '2026-12-01T13:21:49.540819-06:00', 'end_date': None, 'schema_end_date': '2027-12-15T23:01:00.119420-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $79.0 (Lifetime Deal): BYOK Signal Leads / mo: 10,000; Enrich Credits (One-Time): 300; Managed AI Runs (1x): 150; Team Members: 1 User
- **2 Codes** $158.0 (Lifetime Deal): BYOK Signal Leads / mo: 25,000; Enrich Credits (One-Time): 600; Managed AI Runs (1x): 400; Team Members: Up to 3
- **3 Codes** $237.0 (Lifetime Deal): BYOK Signal Leads / mo: 75,000; Enrich Credits (One-Time): 900; Managed AI Runs (1x): 1,000; Team Members: Up to 10

### Pre-fill: overlap and gap
- AppSumo subcategory `sales-outreach` -> capability pool `lead_data` (capability-pools.md section 8)
- Owned tools in that pool (capabilities.csv): Influencify [Low] License Tier 1 x1; LeadRocks [Low] Code-based x1 -> 1 Code

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/mcp/zapier/make but the entry-tier list does not confirm it (unverified)
- Real limits: **2** - 0/4 entry-tier items are No/0. Key: BYOK Signal Leads / mo: 10,000; Enrich Credits (One-Time): 300; Managed AI Runs (1x): 150; Team Members: 1 User
- Vendor health: **0** - 0 reviews; founded 2025-07
- Price/budget fit: **2** - Entry $79 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **How is LeadBrik different from Apollo, ZoomInfo, Lusha, or LeadOcean?** Static B2B databases and scrapers rely on stale LinkedIn profiles with zero buying signals, zero 50-state corporate matching, and no native CRM/sequencer sync. LeadBrik discovers businesses with live buying signals (ads, hiring, review drag, after-hours gaps), resolves the real owner via 75M+ 50-sta
- **Do AppSumo enrichment credits expire, and how does BYOK work?** Your 300 / 600 / 900 enrichment credits and 150 / 400 / 1,000 Managed AI runs are one-time, non-expiring starter packs. Your BYOK discovery cap (10,000 / 25,000 / 75,000 leads/mo) refills every 30 days forever at 0 LeadBrik credits, and connecting your own Gemini/OpenAI/Claude key gives you unlimite
- **Is Claude Remote MCP, ChatGPT Actions & REST API included on Tier 1 ($79)?** Yes! Every AppSumo tier (Tier 1, Tier 2, and Tier 3) includes our Claude Remote MCP server (/mcp), ChatGPT Custom GPT Actions, and full REST API. Claude can discover leads filtered by rating, review count, 24/7 hours, website status, and country, enrich owner cell phones, verify emails, and push str
- **Can I enrich LinkedIn profile URLs or my own CSV lists?** Yes. Paste LinkedIn profile URLs or upload a CSV to enrich verified direct cell phones, personal emails, and direct work emails without browser extensions or LinkedIn cookies.
- **Do I keep access to leads I have already unlocked?** Yes. Re-querying, filtering, and exporting your unlocked leads to CSV, HubSpot, GoHighLevel, PlusVibe, Instantly, lemlist, Clay, Zapier, or Make always costs 0 credits.
- **How does code stacking work?** Each $79 code stacks on the same LeadBrik account up to 3 codes total: Tier 1 Solo (300 credits, 150 AI runs, 10k BYOK/mo, 1 seat) -> Tier 2 Agency (600 credits, 400 AI runs, 25k BYOK/mo, 3 seats) -> Tier 3 Scale (900 credits, 1,000 AI runs, 75k BYOK/mo, 10 seats). All tiers include Claude MCP, Chat

### Top Q&A
- 2026-12-08 **Support is Zero** Any plans in future for Custom Endpoint BYOK?
  - founder: Which custom endpoint are you talking about?

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 2 | |
| Real limits | 10 | 2 | |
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

_Next: read full Q&A with `python3 qa_fetch.py leadbrik` then `python3 qa_scan.py leadbrik`._
