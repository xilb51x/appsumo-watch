# PromptVeil Studio  
https://appsumo.com/products/promptveil-studio/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2027-01-01T06:31:59-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Pro Lifetime (3 Devices) at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 2
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 1
- Vendor founded: 2026-10-01; dates {'start_date': '2026-12-31T15:13:49.006864-06:00', 'end_date': None, 'schema_end_date': '2028-01-01T04:57:16.596694-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Pro Lifetime (3 Devices)** $49.0 (Lifetime Deal): Workstations included: 3
- **Team Lifetime (5 Devices)** $69.0 (Lifetime Deal): Workstations included: 5

### Pre-fill: overlap and gap
- AppSumo subcategory `vpn-privacy` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **0** - No API, webhook or MCP mentioned for this deal
- Real limits: **5** - 0/1 entry-tier items are No/0. Key: Workstations included: 3
- Vendor health: **0** - 0 reviews; founded 2026-10
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **How can I verify that no document text is ever sent to a server?** PromptVeil Studio enforces a browser-level Content-Security-Policy of connect-src 'none' on the document workspace. Even if you disconnect Wi-Fi completely, every detector, Word/Excel/PDF rebuilder, and restoration vault runs identically in local RAM. License validation happens exclusively on a sepa
- **What is the difference between Redaction and Pseudonymization?** Permanent Redaction strips the underlying data and replaces it with [NAME_1] or solid black PDF bars, irreversible, meant for documents leaving your firm. Pseudonymization swaps entities for realistic stand-ins and shifts dates/amounts proportionally so AI can reason accurately, while keeping the en
- **Does automated detection replace human review?** No. PromptVeil automates the heavy lifting across text, Track Changes, and metadata, and flags embedded images, but context or pixels inside photos can still identify someone. Always review the preview before sharing externally.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 0 | |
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

_Next: read full Q&A with `python3 qa_fetch.py promptveil-studio` then `python3 qa_scan.py promptveil-studio`._
