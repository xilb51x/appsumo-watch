# VideoSupport  
https://appsumo.com/products/videosupport/

**Why in this batch:** RADAR (labs); rating None -> 5  
**Fetched:** 2026-12-10T12:12:55-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Starter at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: 5.00 from 1 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 1}; questions 0; buyers 1
- Vendor founded: 2026-05-01; dates {'start_date': '2026-09-17T15:40:47.377620-05:00', 'end_date': None, 'schema_end_date': '2027-12-10T11:12:54.750895-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Starter** $49.0 (Lifetime Deal): Users: 2; AI reviews: 100/month; Videos: 300/month; Video retention: 30 days; Sentiment & escalation detection: No; API access & custom branding: No; Support level: Standard
- **Growth** $99.0 (Lifetime Deal): Users: 5; AI reviews: 200/month; Videos: 1,000/month; Video retention: 90 days; Sentiment & escalation detection: Yes; API access & custom branding: No; Support level: Priority (48h)
- **Agency** $199.0 (Lifetime Deal): Users: 10; AI reviews: 300/month; Videos: 5,000/month; Video retention: 365 days; Sentiment & escalation detection: Yes; API access & custom branding: Yes; Support level: Premium dedicated

### Pre-fill: overlap and gap
- AppSumo subcategory `helpdesk` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **1** - Entry tier says: API access & custom branding: No
- Real limits: **4** - 2/7 entry-tier items are No/0. Key: Users: 2; AI reviews: 100/month; Videos: 300/month; Video retention: 30 days
- Vendor health: **0** - 1 reviews, 5.00 avg; founded 2026-05
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **How does VideoSupport work?** An agent drops a recording link into any chat widget, CRM, or ticket, and the customer records the issue on desktop or mobile with nothing to install. The video, transcript, and an AI-drafted answer appear right in the conversation.
- **Do customers need to install an app?** No. It works as a link in the browser on desktop or mobile, with nothing to install or approve.
- **What does the AI visual triage do?** During recording, it detects devices like routers, printers, monitors, laptops, and phones in real time, surfaces a likely issue hint, and attaches a structured detection summary to the video.
- **What platforms does VideoSupport integrate with?** It works inside HubSpot, Intercom, Zendesk, Crisp, and Monday.com, giving teams one-click recording requests directly in their existing workflow.
- **Can VideoSupport capture technical bugs?** Yes. Screen recording lets the customer show the exact flow that's breaking, and the transcript captures what they say as they walk through it.
- **What's the difference between my video limit and my AI review limit?** Both reset every month. Your video allowance covers recording and storage. Your AI review allowance covers the transcript, triage, and drafted answer: 100 a month on Starter, 200 on Growth, and 300 on Agency. You can keep recording after your AI reviews run out for the month; those videos just won't

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 1 | |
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

_Next: read full Q&A with `python3 qa_fetch.py videosupport` then `python3 qa_scan.py videosupport`._
