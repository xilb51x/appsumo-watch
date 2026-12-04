# Snag  
https://appsumo.com/products/snag/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-04T14:51:03-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Lifetime Capture at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 1
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-05-15; dates {'start_date': '2026-12-04T13:33:06.837735-06:00', 'end_date': None, 'schema_end_date': '2027-12-04T13:51:03.027881-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Lifetime Capture** $49.0 (Lifetime Deal): MCP Server: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `dev-utilities` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **5** - Entry tier lists: MCP Server: Yes
- Real limits: **5** - 0/1 entry-tier items are No/0. Key: MCP Server: Yes
- Vendor health: **0** - 0 reviews; founded 2026-05
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Does it work with Cursor or Claude Code?** Yes. From the Capture plan up, Snag exposes captured evidence over MCP, so Cursor, Claude Code or Copilot can read it and open the PR themselves.
- **Can I really have unlimited reporters on a flat plan?** Yes. Every plan has unlimited members and reporters: you pay per workspace, not per seat. Capture is unlimited from the Capture plan up, and Free includes 15 captures a month.
- **Who is behind Snag?** Snag is built by Drew Stockler and operated by Digital Ventures Conglomerate Limited.
- **Do I need Jira?** No. Tickets land on your Snag board by default, with replay, console and network attached. Connect Jira or GitHub Issues when you want them there too, it's a toggle, not a prerequisite.
- **Helpful links** - Help Center - drew stockler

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

_Next: read full Q&A with `python3 qa_fetch.py snag` then `python3 qa_scan.py snag`._
