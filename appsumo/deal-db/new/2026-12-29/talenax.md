# Talenax  
https://appsumo.com/products/talenax/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-29T06:32:30-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Tier 1 at $69.0 (Plus price on listing: $62.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-01-01; dates {'start_date': '2026-12-29T02:25:23.367673-06:00', 'end_date': None, 'schema_end_date': '2027-12-29T05:02:26.257329-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Tier 1** $69.0 (Lifetime Deal): Active clients: 5; Team seats: 2; Auto Apply/mo: 60; Tailored resumes/mo: 60; AI cover letters/mo: 60; AI match and map runs/mo: 60; Saved resumes: Unlimited; Agency workspaces: 1
- **Tier 2** $149.0 (Lifetime Deal): Active clients: 15; Team seats: 5; Auto Apply/mo: 150; Tailored resumes/mo: 150; AI cover letters/mo: 150; AI match and map runs/mo: 150; Saved resumes: Unlimited; Agency workspaces: 1
- **Tier 3** $249.0 (Lifetime Deal): Active clients: 35; Team seats: 12; Auto Apply/mo: 250; Tailored resumes/mo: 250; AI cover letters/mo: 250; AI match and map runs/mo: 250; Saved resumes: Unlimited; Agency workspaces: 1

### Pre-fill: overlap and gap
- AppSumo subcategory `hr-resumes` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **0** - No API, webhook or MCP mentioned for this deal
- Real limits: **5** - 0/8 entry-tier items are No/0. Key: Active clients: 5; Team seats: 2; Auto Apply/mo: 60; Tailored resumes/mo: 60
- Vendor health: **0** - 0 reviews; founded 2026-01
- Price/budget fit: **2** - Entry $69 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Who is Talenax for?** Career coaches, resume writers, reverse recruiters, outplacement providers and career centers: anyone who runs a job search for someone else. It is not an applicant tracking system for employers, and it does not do payroll, timesheets or invoicing.
- **Does Auto Apply work on every job site?** No. It fills in applications on Greenhouse and Ashby job pages. For any other site you apply yourself and add the job to the client's tracker, and the replies are tracked the same way.
- **Are applications sent without me checking them?** No. Auto Apply prepares the application, and a person on your team checks it and presses Submit. You can also require the client's approval first. If an employer asks an extra question, the job is marked so you can answer it.
- **How does Talenax know that an employer replied?** You add a forwarding rule in Gmail or Outlook that sends job emails to the client's own tracking address. Talenax reads each one and updates the matching application. If it is not sure, the email waits in Needs review for you to confirm.
- **What do my clients see?** A private, read-only page with their applications, statuses and interviews, opened from a link with no login. You can also invite them to their own workspace to message you and approve jobs. Clients only ever see their own search.
- **Which clients count toward my limit?** Every client who is not marked as placed, including paused ones. When a client gets a job, mark them placed: their history stays and the slot is free for someone new.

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
| Price/budget fit | 10 | 2 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py talenax` then `python3 qa_scan.py talenax`._
