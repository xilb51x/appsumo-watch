# CorkVote  
https://appsumo.com/products/corkvote/

**Why in this batch:** RADAR (labs); price $149.0 -> $164.0; Plus price $134.1 -> $147.6; tiers [['License Tier 1', 149.0], ['License Tier 2', 269.0], ['License Tier 3', 399.0]] -> [['License Tier 1', 164.0], ['License Tier 2', 269.0], ['License Tier 3', 399.0]]  
**Fetched:** 2026-12-22T06:31:48-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: License Tier 1 at $164.0 (Plus price on listing: $147.6)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 1; buyers 0
- Vendor founded: 2026-11-14; dates {'start_date': '2026-12-20T16:20:21.000470-06:00', 'end_date': None, 'schema_end_date': '2027-12-22T05:28:10.752710-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **License Tier 1** $164.0 (Lifetime Deal): Boards: 1; Agent mode: Ask first; Agent credit pool: None; Agent credits / month: 80; Answers, specs or plans: ~5 a month; Emails / month: 200; Board visits / month: 330; Live views / month: 275; Voter posts / month: 165; Signed-in requests: 430; Team members: 2; Stored data: 11 MB
- **License Tier 2** $269.0 (Lifetime Deal): Boards: 3; Agent mode: Autopilot; Agent credit pool: 1,000; Agent credits / month: 80; Answers, specs or plans: ~60 from pool; Emails / month: 300; Board visits / month: 1,200; Live views / month: 1,000; Voter posts / month: 600; Signed-in requests: 800; Team members: 5; Stored data: 30 MB
- **License Tier 3** $399.0 (Lifetime Deal): Boards: Unlimited; Agent mode: Autopilot; Agent credit pool: 1,050; Agent credits / month: 81; Answers, specs or plans: ~60 from pool; Emails / month: 400; Board visits / month: 3,150; Live views / month: 2,625; Voter posts / month: 1,575; Signed-in requests: 1,050; Team members: 5; Stored data: 55 MB

### Pre-fill: overlap and gap
- AppSumo subcategory `feedback-reviews` -> capability pool `forms_surveys` (capability-pools.md section 13)
- Owned tools in that pool (capabilities.csv): MetaSurvey [Med] Code-based x3 -> Plan 2

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/mcp/webhook/make but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/12 entry-tier items are No/0. Key: Boards: 1; Agent mode: Ask first; Agent credit pool: None; Agent credits / month: 80
- Vendor health: **0** - 0 reviews; founded 2026-11
- Price/budget fit: **0** - Entry $164 vs ~$100 November discretionary (no business tool budget); refund 60 days — over budget

### FAQ (first 6)
- **What happens when I reach a limit?** Nothing is deleted and nothing is charged. Agent credits: once the month's credits (and, on Tiers 2 and 3, the one-time pool) are used, agents pause until the 1st (UTC), or buy a credit pack (1,000 / 3,000 / 7,000 credits for US$10 / $25 / $50; they never expire). Emails: daily digests wait and new 
- **What does "lifetime" cover?** The app, your boards and everything on them, for as long as CorkVote runs, with no end date. Your monthly allowances (credits, emails, visits, views, posts, signed-in requests) renew on the 1st (UTC) for life, Tiers 2 and 3 add a one-time credit pool that never expires, and packs add more whenever y
- **How do I redeem?** 1. On AppSumo, open your products and click Activate now next to CorkVote. 2. CorkVote confirms your licence with AppSumo. 3. Logged in already? You land on Plan. Otherwise create your account (work email and password, or Google), or switch to Log in. No card is asked for. 4. If asked, confirm your 
- **Which AI models run the agents?** Quick work (sorting, capturing, translating, ranking, announcing, upkeep) runs on Claude Haiku 5.5; answers, specs and project plans on Claude Opus 5.5.
- **Can I upgrade or get a refund?** Both on AppSumo. An upgrade moves you to the new tier by itself and keeps your activation date; a downgrade deletes nothing. A refund returns the workspace to the Free plan with all its data.
- **Do my customers need an account to vote?** No. The first vote asks for an email address and sends one link; opening it makes the vote count, and if your product signs its users in, it can sign them in to the board too, with no email step.

### Top Q&A
- 2026-12-21 **Do voters get the "it shipped" update in their own language?** The part I like most is voters hearing when their request actually ships, since most boards go silent after the vote. For a Brazilian user base, that closing message matters most when it lands in Portuguese, or it reads like automation noise. Curious
  - founder: Good question, and the honest answer for before today: those emails were English only. Your board's buttons and headings already switched to Portuguese for visitors, but the "it shipped" email, the vote confirmation email and the unsubscribe page were all in English. That is now changed. In Settings > Emails to voters you choose the language of vot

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
| Price/budget fit | 10 | 0 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py corkvote` then `python3 qa_scan.py corkvote`._
