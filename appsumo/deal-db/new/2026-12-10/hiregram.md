# Hiregram  
https://appsumo.com/products/hiregram/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-10T12:11:16-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Prep at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-05-13; dates {'start_date': '2026-12-09T12:27:52.815536-06:00', 'end_date': None, 'schema_end_date': '2027-12-10T11:11:16.366897-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Prep** $49.0 (Lifetime Deal): Mock interviews a month: 5; AI chat messages a month: 200; Job-specific ATS checker: No
- **Pro** $99.0 (Lifetime Deal): Mock interviews a month: 10; AI chat messages a month: 500; Job-specific ATS checker: Yes
- **Sprint** $199.0 (Lifetime Deal): Mock interviews a month: 20; AI chat messages a month: Unlimited; Job-specific ATS checker: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `hr-resumes` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions make but the entry-tier list does not confirm it (unverified)
- Real limits: **4** - 1/3 entry-tier items are No/0. Key: Mock interviews a month: 5; AI chat messages a month: 200; Job-specific ATS checker: No
- Vendor health: **0** - 0 reviews; founded 2026-05
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What does Hiregram include?** Live mock interviews with our AI voice agent, each followed by a scored report. Plus a resume editor with an ATS Score, where our AI helps you fix and tailor your resume.
- **How is this different from practising with ChatGPT?** Our voice agent interviews you out loud, follows up on your answers, and remembers what you covered in earlier interviews. Your report scores how you said things as well as what you said, with each point tied to the moment in your transcript and audio.
- **Is it only for tech roles?** No. Our voice agent builds each interview from your resume and the job you want, so it works for business, healthcare, design, teaching and more, and the coding rounds are there when you need them.
- **Which interview rounds can I practise?** Resume deep-dive, behavioral, DSA with a live code editor, CS fundamentals, MAANG-style, guesstimates and puzzles, in any order and at the difficulty you pick.
- **How long is an interview?** From about 10 minutes for a guesstimate or puzzle to about 20 for a resume or coding round. A MAANG-style round runs up to 45 minutes.
- **When do I get my report?** A few minutes after a full interview ends, and it stays in your account.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 2 | |
| Real limits | 10 | 4 | |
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

_Next: read full Q&A with `python3 qa_fetch.py hiregram` then `python3 qa_scan.py hiregram`._
