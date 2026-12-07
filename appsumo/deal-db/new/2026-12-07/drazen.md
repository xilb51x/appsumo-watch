# Drazen  
https://appsumo.com/products/drazen/

**Why in this batch:** RADAR (labs); price $17.0 -> $39.0; Plus price $15.3 -> $35.1; tiers [['1 Code', 17.0], ['2 Codes', 34.0], ['3 Codes', 51.0], ['4 Codes', 68.0], ['5 Codes', 85.0]] -> [['1 Code', 39.0], ['2 Codes', 78.0], ['3 Codes', 117.0], ['4 Codes', 156.0], ['5 Codes', 195.0]]  
**Fetched:** 2026-12-07T06:31:26-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $39.0 (Plus price on listing: $35.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 5
- Rating: 5.00 from 5 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 5}; questions 4; buyers 49
- Vendor founded: 2026-09-01; dates {'start_date': '2026-12-02T07:21:51.849733-06:00', 'end_date': None, 'schema_end_date': '2027-12-07T05:31:25.505407-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $39.0 (Lifetime Deal): Instagram accounts: 2
- **2 Codes** $78.0 (Lifetime Deal): Instagram accounts: 4
- **3 Codes** $117.0 (Lifetime Deal): Instagram accounts: 6
- **4 Codes** $156.0 (Lifetime Deal): Instagram accounts: 8
- **5 Codes** $195.0 (Lifetime Deal): Instagram accounts: 10

### Pre-fill: overlap and gap
- AppSumo subcategory `social-media-management` -> capability pool `social_posting` (capability-pools.md section 5)
- Owned tools in that pool (capabilities.csv): Followr [High] Code-based x10 -> 10 Codes; Followr Studio [High] License Tier 3 x1; QuickReel [High] License Tier 4 x1; brainer.ceo [Med] Tier 4 (Growth) x1

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/mcp but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/1 entry-tier items are No/0. Key: Instagram accounts: 2
- Vendor health: **1** - 5 reviews, 5.00 avg; founded 2026-09
- Price/budget fit: **3** - Entry $39 vs ~$100 November discretionary (no business tool budget); refund 60 days
- Unanswered top questions: 2

> AppSumo review summary: Customers appreciate Drazen for its cost-effectiveness, user-friendly setup, and seamless integration with existing workflows. Many creators highlight the significant savings compared to other DM automation tools, along with the quick connection to their content. Minor drawbacks include the simplicity of its features and the need for occasional troubleshooting. However, the overwhelming positive feedback makes it clear that Drazen is a fantastic investment for content creators. With a lifetime deal that covers multiple accounts, it's a no-brainer to give it a try!

### FAQ (first 6)
- **Is this allowed by Instagram?** Yes. Drazen runs on Meta's official Instagram API and is approved by Meta App Review for comment and message automation. You connect through Instagram's own login and Drazen never asks for your password.
- **Do my followers get spammed?** No. Someone only gets a DM when they comment your trigger word, and Instagram's rules allow exactly one DM per comment. Public replies rotate between variants so your comment section doesn't look copy-pasted.
- **What do I need to get started?** An Instagram professional account (Business or Creator, free to switch in the app) and a post you want comments on. Setup takes about a minute.
- **Can I run more than one Instagram account?** Yes. Each account is its own workspace and you switch between them from a dropdown.
- **Why does the app show the name Scorper-IG on Instagram's consent screen?** Scorper is Drazen's sister product, and Drazen runs on the same parent company's Meta-approved app. It's the same owners and same approval, nothing third-party.

### Top Q&A
- 2026-12-07 **Price increase** I understand why you increased the price but every other deal on this site gives a countdown before the price increase. Why was there no heads up about the price increase?
  - (no founder reply)
- 2026-12-06 **Pre Sales Questions** May I ask some presales questions, does Drazen have below features? 1) CRM 2) Visual chatbot builder 3) Multi-step conversations 4) Lead capture (able to collect name, email & contact number)? 5) Lead tagging 6) AI chatbot 7) Broadcasts
  - (no founder reply)
- 2026-12-05 **Plans for Facebook Meta?** Hi, I have seen you are an Official Meta API approved. Do you think it can be used also for Facebook comments, when someone is mentioned or tagged?
  - founder: Hi Laur, our Meta approval covers Instagram only at the moment, so Facebook Page comments, mentions and tags are not supported yet. Tell me which flow you want most (comments on a Page post, or tags) and I will log your vote.
- 2026-12-04 **Stop Gap** Is it limited to just a word or phrases can be set? Also, what guardrails can be set & where? (in the app or in Claude) ex: keyword is "hiring" but recruitment agency accounts should not be DM'd - only specific types of accounts.
  - founder: Phrases work fine, and you can set as many triggers as you like per automation. In the app you pick Contains (trigger anywhere in the comment) or Exact (the comment must be only that trigger), and each automation runs on one post you choose. On your example, matching reads the comment text, not who wrote it, so there is no way to exclude recruitmen

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 2 | |
| Real limits | 10 | 5 | |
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

_Next: read full Q&A with `python3 qa_fetch.py drazen` then `python3 qa_scan.py drazen`._
