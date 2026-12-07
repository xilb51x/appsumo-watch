# Staff Engineer  
https://appsumo.com/products/staff-engineer/

**Why in this batch:** RADAR (labs); price $99.0 -> $49.0; Plus price $89.1 -> $44.1; tiers [['Full pack', 99.0]] -> [['Full pack', 49.0]]  
**Fetched:** 2026-12-07T06:31:36-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Full pack at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 1
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 1
- Vendor founded: 2026-06-21; dates {'start_date': '2026-12-02T10:02:43.760101-06:00', 'end_date': None, 'schema_end_date': '2027-12-07T05:31:36.070676-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Full pack** $49.0 (Lifetime Deal): Skills included: 15+; Future skills and updates: Yes; DigitalOcean production: Yes; CI/CD with GitHub Actions: Yes; New Relic monitoring: Yes; Transactional email: Yes; File uploads: Yes; Custom domains: Yes; Staging environment: Yes; Pull request previews: Yes; Self-hosted secrets: Yes; Developers per license: 1

### Pre-fill: overlap and gap
- AppSumo subcategory `dev-utilities` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **0** - No API, webhook or MCP mentioned for this deal
- Real limits: **5** - 0/12 entry-tier items are No/0. Key: Skills included: 15+; Developers per license: 1
- Vendor health: **0** - 0 reviews; founded 2026-06
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What exactly do I get?** 15+ Claude Code skills: squidapp, squidops, squidhelp, squidup, squidupgrade, squidinfra, squidci, squidmon, squidpush, squidflow, squidmail, squidstore, squiddomain, squidstage, squidfeature and squidsecrets. Every skill added later is included.
- **Do skills get updated after I buy?** Yes. Run /squidup and you get every update and every new skill, for the life of your license.
- **What do I need to use it?** Claude Code, plus the usual macOS developer tools for the infra skills: brew, Docker through OrbStack, and Doppler. The /squidops skill checks all of it and tells you what is missing.
- **How is this different from just prompting Claude?** Prompts improvise, so you get a different setup each time. These skills run deterministic, tested scripts that wire the same stack the same way on every run.
- **Can my team use one license?** A license is per developer and covers every machine and project, commercial work included. Teams buy one license per developer.
- **Do the skills send my code or secrets anywhere?** No. The skills run on your machine with your own CLI logins; the only request to staffengineer.dev is the license check and download during install or update.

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

_Next: read full Q&A with `python3 qa_fetch.py staff-engineer` then `python3 qa_scan.py staff-engineer`._
