# Posteria  
https://appsumo.com/products/posteria/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-10T12:11:54-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Personal at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 2
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 1
- Vendor founded: 2025-06-25; dates {'start_date': '2026-11-24T01:00:46.523894-06:00', 'end_date': None, 'schema_end_date': '2027-12-10T11:11:29.692889-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Personal** $49.0 (Lifetime Deal): User seats: 1; Team roles & permissions: No; Team task assignment: No
- **Business** $599.0 (Lifetime Deal): User seats: 5; Team roles & permissions: Yes; Team task assignment: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `social-media-management` -> capability pool `social_posting` (capability-pools.md section 5)
- Owned tools in that pool (capabilities.csv): Followr [High] Code-based x10 -> 10 Codes; Followr Studio [High] License Tier 3 x1; QuickReel [High] License Tier 4 x1; brainer.ceo [Med] Tier 4 (Growth) x1

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/mcp but the entry-tier list does not confirm it (unverified)
- Real limits: **2** - 2/3 entry-tier items are No/0. Key: User seats: 1; Team roles & permissions: No; Team task assignment: No
- Vendor health: **0** - 0 reviews; founded 2025-06
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What is the difference between Personal and Business?** Personal is for one user. Business includes five users total, including the owner, plus team roles and task assignment. Both offers include the core content calendar, supported publishing, unified inbox, reporting, and MCP.
- **How do I activate Posteria and use the mobile apps?** Redeem your AppSumo purchase through Posteria on the web. Once activated, sign in with the same Posteria account in the iOS or Android app.
- **What can ChatGPT and Claude do through MCP?** With your permission, they can draft and schedule posts, check publication results, read and summarize available inbox conversations, and create or manage tasks. You choose which brands and actions the connection can access.
- **Do I need an AI API key?** MCP uses your ChatGPT or Claude account and OAuth connection. Posteria’s separate automatic inbox replies use your own key from a supported AI provider, which bills your usage directly.
- **Where can I publish?** Posteria supports professional Instagram accounts, Facebook Pages, personal and company LinkedIn, YouTube, and TikTok. Formats vary by channel. Personal Instagram uses scheduled reminders for manual posting.
- **Which messages appear in the unified inbox?** The inbox supports available Instagram and Facebook conversations, WhatsApp Business messages, and your website live chat. Exact actions depend on the channel and your account permissions.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 2 | |
| Real limits | 10 | 2 | |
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

_Next: read full Q&A with `python3 qa_fetch.py posteria` then `python3 qa_scan.py posteria`._
