# Saavos  
https://appsumo.com/products/saavos/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-29T06:32:25-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 5
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-05-03; dates {'start_date': '2026-12-28T23:52:37.624030-06:00', 'end_date': None, 'schema_end_date': '2027-12-29T05:02:28.375443-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $49.0 (Lifetime Deal): Websites: 1; Answers a month: 1,000; Pages per website: 100; Sources per website: 10; Visitor analytics: No; Remove Saavos badge: No; Buttons in chat: No
- **2 Codes** $98.0 (Lifetime Deal): Websites: 2; Answers a month: 2,000; Pages per website: 500; Sources per website: 25; Visitor analytics: Yes; Remove Saavos badge: Yes; Buttons in chat: Yes
- **3 Codes** $147.0 (Lifetime Deal): Websites: 3; Answers a month: 3,000; Pages per website: 500; Sources per website: 25; Visitor analytics: Yes; Remove Saavos badge: Yes; Buttons in chat: Yes
- **4 Codes** $196.0 (Lifetime Deal): Websites: 4; Answers a month: 4,000; Pages per website: 500; Sources per website: 25; Visitor analytics: Yes; Remove Saavos badge: Yes; Buttons in chat: Yes
- **5 Codes** $245.0 (Lifetime Deal): Websites: 5; Answers a month: 5,000; Pages per website: 500; Sources per website: 25; Visitor analytics: Yes; Remove Saavos badge: Yes; Buttons in chat: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `chatbots` -> capability pool `ai_chat_agents` (capability-pools.md section 21)
- Owned tools in that pool (capabilities.csv): Pickaxe [Med] License Tier 2 x1; NeuroBlock [High] Code-based x3 -> 3 Codes

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api but the entry-tier list does not confirm it (unverified)
- Real limits: **3** - 3/7 entry-tier items are No/0. Key: Websites: 1; Answers a month: 1,000; Pages per website: 100; Sources per website: 10
- Vendor health: **0** - 0 reviews; founded 2026-05
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Is this really lifetime access?** Yes. You pay once and keep your websites, your monthly answers and updates to those features for as long as Saavos runs.
- **What counts as an answer?** One reply from the bot to a visitor. Tests you run from your dashboard don't count.
- **What happens when I reach the monthly limit?** The bot tells visitors it has reached its limit and starts again next month. Adding a code raises the limit.
- **Will it work on my website?** Yes, if you can add one line of code to it. There are step-by-step guides for WordPress, Shopify and Webflow.
- **Which AI model does it use?** Lifetime plans run on Claude Haiku 5.5 from Anthropic, a small, fast model. Our other paid plans use a larger Claude model.
- **Does the bot update when my website changes?** One click makes it read your site again. It doesn't do this by itself yet.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 2 | |
| Real limits | 10 | 3 | |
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

_Next: read full Q&A with `python3 qa_fetch.py saavos` then `python3 qa_scan.py saavos`._
