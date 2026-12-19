# EasyEnv  
https://appsumo.com/products/easyenv/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-19T06:32:08-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Team at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 1
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2024-01-01; dates {'start_date': '2026-12-18T22:39:08.169946-06:00', 'end_date': None, 'schema_end_date': '2027-12-19T05:32:07.547560-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Team** $49.0 (Lifetime Deal): Interviews: 10, one time; Challenges per interview: Unlimited; Interviewer seats: Unlimited; AI tokens: 2M, one time; Storage: 1 GB

### Pre-fill: overlap and gap
- AppSumo subcategory `hr-resumes` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions make but the entry-tier list does not confirm it (unverified)
- Real limits: **3** - 0/5 entry-tier items are No/0. Key: Interviews: 10, one time; Challenges per interview: Unlimited; Interviewer seats: Unlimited; AI tokens: 2M, one time
- Vendor health: **1** - 0 reviews; founded 2024-01
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **How is EasyEnv different from CoderPad or HackerRank?** EasyEnv runs candidates in a production-like environment with a full toolchain (Docker, Kubernetes, Postgres, the language of choice) instead of a sandboxed editor. You assess engineers on real work: debugging, configuring services, reading logs. CoderPad and HackerRank assess code in a stripped-dow
- **Can candidates use AI like Copilot or Claude during an EasyEnv interview?** Yes, and that is the point. EasyEnv lets you choose: block AI for fundamentals, allow it for AI literacy assessments, or score the candidate on how they direct the model. Session recording captures every prompt and response, so you grade the collaboration, not just the output.
- **What is the difference between a live interview and a take-home assessment?** A live interview is a shared workspace where interviewer and candidate join the same machine for 30 to 90 minutes. A take-home is an independent assessment a candidate completes on their own schedule. Both record the full session, terminal activity and the candidate's screen.
- **How do hands-on challenges work?** Each challenge is a workspace booted from an intentionally broken Ansible role. The candidate logs in, diagnoses the failure, and fixes it. Scoring is based on time-to-resolution and quality of the fix.
- **How long does it take to set up our first interview?** Most teams launch their first interview within an hour. You pick a recipe, write or import questions, and send the candidate a link. No infrastructure to provision, no VPN setup, no Docker images to maintain.
- **Where is candidate data stored, and is it GDPR-compliant?** Workspaces and recordings are stored in the EU. Candidates consent to recording before the session starts. Right-to-be-forgotten requests are honored within seven days, and Enterprise plans include a DPA.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 2 | |
| Real limits | 10 | 3 | |
| Vendor health | 10 | 1 | |
| Passive fit | 15 |  | |
| Bots that would use it | 5 |  | |
| Side-hustle angle | 5 |  | |
| Price/budget fit | 10 | 3 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py easyenv` then `python3 qa_scan.py easyenv`._
