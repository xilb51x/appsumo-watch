# FormWhisper  
https://appsumo.com/products/formwhisper/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-13T21:35:12-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: License Tier 1 at $69.0 (Plus price on listing: $62.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-11-14; dates {'start_date': '2026-12-13T15:39:40.460434-06:00', 'end_date': None, 'schema_end_date': '2027-12-13T20:35:12.321571-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **License Tier 1** $69.0 (Lifetime Deal): Responses a month: 250; Form page views a month: 800; AI-assisted responses/mo: 25; AI actions a month: 10; Forms kept: 25; Emails a month: 40; API calls a month: None; Google Sheets feeds: None; Must-have details: Up to 8; Credit packs for extra AI: Available
- **License Tier 2** $129.0 (Lifetime Deal): Responses a month: 300; Form page views a month: 1,200; AI-assisted responses/mo: 75; AI actions a month: 25; Forms kept: 75; Emails a month: 60; API calls a month: 500; Google Sheets feeds: None; Must-have details: Up to 8; Credit packs for extra AI: Available
- **License Tier 3** $279.0 (Lifetime Deal): Responses a month: 600; Form page views a month: 2,000; AI-assisted responses/mo: 190; AI actions a month: 40; Forms kept: 250; Emails a month: 90; API calls a month: 3,000; Google Sheets feeds: 1 (750 reads a month); Must-have details: Up to 8; Credit packs for extra AI: Available

### Pre-fill: overlap and gap
- AppSumo subcategory `form-builders` -> capability pool `forms_surveys` (capability-pools.md section 13)
- Owned tools in that pool (capabilities.csv): MetaSurvey [Med] Code-based x3 -> Plan 2

### Auto-scores (0-5)
- API/webhook/MCP in tier: **1** - Entry tier says: API calls a month: None
- Real limits: **5** - 0/10 entry-tier items are No/0. Key: Responses a month: 250; Form page views a month: 800; AI-assisted responses/mo: 25; AI actions a month: 10
- Vendor health: **0** - 0 reviews; founded 2026-11
- Price/budget fit: **2** - Entry $69 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What does lifetime access mean?** You can use FormWhisper for as long as it is offered, and your tier's monthly AI actions and AI-assisted responses are guaranteed for 3 years from activation. After that you keep the app and every feature that doesn't use AI, and you can buy credit packs for more AI.
- **What counts as an AI action, and are follow-ups included?** An AI action is a form build, AI template, summary or intake review, on our fast model; at most 5, 10 or 20 a day by tier, renewing on the 1st (UTC). Follow-ups and briefs are counted separately, as AI-assisted responses, and a response is counted only when the AI is actually used: a follow-up quest
- **What happens at a limit?** Forms rest politely until the 1st (UTC); nothing sent is lost, and you get one email. When the month's AI-assisted responses are used up, answers still arrive in full without follow-ups, and when AI actions run out you can wait for the 1st or use a one-time credit pack.
- **Will the AI ask my clients something strange?** Follow-ups are capped at one per question and three per response, email, date and number questions never get one, and the AI is told to skip names and clear-cut choices. Each form has a box where you tell it what to dig into, and if the AI is slow or fails the form simply moves on.
- **Does the AI decide what is missing from a brief?** No. Code rules check each answer against the must-have details you set, so "ASAP" does not count as a date, and the AI can only mark a detail as found with a quote that is in what the client typed and passes the same rule.
- **What does the AI see, and when?** It reads your one-sentence description when you build a form, the form and the answers so far when deciding on a follow-up, the answers when it writes the tidied copy and the brief you ask for, and your recent responses when you click Summarize. The model is Anthropic's Claude, called through its AP

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 1 | |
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

_Next: read full Q&A with `python3 qa_fetch.py formwhisper` then `python3 qa_scan.py formwhisper`._
