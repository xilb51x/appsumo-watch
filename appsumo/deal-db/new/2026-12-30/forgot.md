# Forgot  
https://appsumo.com/products/forgot/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-30T06:31:57-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: None days; max stack: 1
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-10-01; dates {'start_date': '2026-12-29T12:35:12.581239-06:00', 'end_date': None, 'schema_end_date': '2027-12-30T05:11:41.015760-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $49.0 (Lifetime Deal): Editors, including you: 3; Calendars: Unlimited; People and viewers: Unlimited; Lifetime access: Yes; Slack + Teams daily post: Yes; Mac app, Chrome extension: Yes; Weekly email recipients: Up to 50; Spreadsheet import: Yes; All future updates: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `calendars` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **0** - No API, webhook or MCP mentioned for this deal
- Real limits: **5** - 0/9 entry-tier items are No/0. Key: Editors, including you: 3; Calendars: Unlimited; People and viewers: Unlimited; Weekly email recipients: Up to 50
- Vendor health: **0** - 0 reviews; founded 2026-10
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Does my team need to sign up or install anything?** No. Only editors sign in. Your team and manager open a read-only link in any browser with no account, or send their dates through a request link that needs no signup.
- **Can my team add their own time off?** Yes. Post a request link in your team chat; each person picks their name, marks their days and sends them with no account, and you accept with any clash named. With this deal you can also invite 2 co-editors, so 3 people can edit.
- **How do I redeem my AppSumo code?** Go to forgot.dev/appsumo, sign in, and paste your code. Your account switches to the Team plan for life with 3 editors. One code per account.
- **Does it work with Slack, Microsoft Teams, Google Calendar or Outlook?** Yes. Subscribe to a calendar feed in Google Calendar, Outlook or Apple Calendar, or post daily who's-out updates to Slack or Microsoft Teams. It can also embed in Notion or Confluence and email a weekly summary.
- **How is this different from an HR leave tool like BambooHR?** HR tools need every employee onboarded and charge per person monthly. In Forgot only editors sign in, your team sends dates through a link, and it also covers on-call, project work and release dates. It doesn't track PTO balances or accruals.
- **Is it a resource planner like Float or Runn?** No. There's no per-seat pricing, setup project, or utilization math. It answers everyday questions: who's out, who's on call, who's on which project, and whether the release date is safe.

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

_Next: read full Q&A with `python3 qa_fetch.py forgot` then `python3 qa_scan.py forgot`._
