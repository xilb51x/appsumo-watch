# Staff Engineer  
https://appsumo.com/products/staff-engineer/

**Why in this batch:** RADAR (labs); rating None -> 5  
**Fetched:** 2026-12-16T00:09:23-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Full pack at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 1
- Rating: 5.00 from 1 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 1}; questions 1; buyers 1
- Vendor founded: 2026-06-21; dates {'start_date': '2026-12-02T10:02:43.760101-06:00', 'end_date': None, 'schema_end_date': '2027-12-15T23:09:22.996542-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Full pack** $49.0 (Lifetime Deal): Skills included: 20+; Future skills and updates: Yes; Existing app check: Yes; DigitalOcean production: Yes; CI/CD with GitHub Actions: Yes; Custom domains: Yes; Staging environment: Yes; Pull request previews: Yes; Launch readiness check: Yes; Search and sharing setup: Yes; New Relic monitoring: Yes; One-step rollback: Yes; Incident response: Yes; Backup restore check: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `dev-utilities` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **0** - No API, webhook or MCP mentioned for this deal
- Real limits: **5** - 0/20 entry-tier items are No/0. Key: Skills included: 20+; Developers per license: 1
- Vendor health: **0** - 1 reviews, 5.00 avg; founded 2026-06
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What exactly do I get?** 24 Claude Code skills: squidapp, squidadopt, squidops, squidhelp, squidup, squidupgrade, squidinfra, squidci, squiddomain, squidstage, squidfeature, squidlaunch, squidseo, squidmon, squidoncall, squidrollback, squidbackup, squidsecrets, squidauth, squidpay, squidmail, squidstore, squidpush and squid
- **Do skills get updated after I buy?** Yes. Run /squidup and you get every update and every new skill, for the life of your license.
- **What do I need to use it?** Claude Code on macOS, Linux or Windows through WSL2, plus Git, Node.js 24 or later and Docker Compose. The /squidops skill checks your tools and sign-ins and tells you what is missing. DigitalOcean hosting and Claude Code are paid separately.
- **How is this different from just prompting Claude?** Prompts improvise, so you get a different setup each time. These skills run deterministic, tested scripts that wire the same stack the same way on every run.
- **Can my team use one license?** A license is per developer and covers every machine and project, commercial work included. Teams buy one license per developer.
- **Do the skills send my code or secrets anywhere?** No. The skills run on your machine with your own CLI logins; the only request to staffengineer.dev is the license check and download during install or update.

### Top Q&A
- 2026-12-13 **Local Host deployment** I had read thru https://staffengineer.dev/ and it seem very technical to me as non-dev. I am building Webapp in local host or laptop now before production. Per review it seem staffengineer.dev is tool to make production with digital ocean. So just to
  - founder: Hi naturepharma.me! Yes, you can build and test your whole web app on your laptop before you put anything online. You don’t need a DigitalOcean account to get started. I designed the entire Staff Engineer pack around the idea that you should be able to run the whole app locally and have it behave the same way it will when you go live. That includes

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
