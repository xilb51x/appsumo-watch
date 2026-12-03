# GAtrends  
https://appsumo.com/products/gatrends/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-03T06:32:09-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Solo at $39.0 (Plus price on listing: $35.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-11-01; dates {'start_date': '2026-12-02T13:01:12.798185-06:00', 'end_date': None, 'schema_end_date': '2027-12-03T05:00:42.954712-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Solo** $39.0 (Lifetime Deal): Keywords: 6; Check frequency: Every 6 hours; Signal history: 30 days; CSV export: No; API requests per day: 1,000; Webhook: No; Telegram chats: 1; Team seats: 1
- **Pro** $99.0 (Lifetime Deal): Keywords: 15; Check frequency: Every 3 hours; Signal history: Full; CSV export: Yes; API requests per day: 5,000; Webhook: No; Telegram chats: 1; Team seats: 1
- **Agency** $199.0 (Lifetime Deal): Keywords: 40; Check frequency: Every hour; Signal history: Full; CSV export: Yes; API requests per day: 20,000; Webhook: Yes; Telegram chats: 5; Team seats: 5

### Pre-fill: overlap and gap
- AppSumo subcategory `content-strategy` -> capability pool `ai_writing` (capability-pools.md section 1)
- Owned tools in that pool (capabilities.csv): First Book ai [High] License Tier 4 x1; Followr [High] Code-based x10 -> 10 Codes; NinjaTools [High] License Tier 2 x2; Vocable AI [High] License Tier 3 x1; EmailWritr [Med] Code-based x1 -> 1 Code; HelloScribe [Med] License Tier 2 x1; Video To Blog [Med] License Tier 2 x2; AISEO.ai [Low] Code-based x1; Bramework [Low] License Tier 1 x1; ConversAI [Low] License Tier 2 x1

### Auto-scores (0-5)
- API/webhook/MCP in tier: **5** - Entry tier lists: API requests per day: 1,000
- Real limits: **4** - 2/8 entry-tier items are No/0. Key: Keywords: 6; Check frequency: Every 6 hours; Signal history: 30 days; CSV export: No
- Vendor health: **0** - 0 reviews; founded 2026-11
- Price/budget fit: **3** - Entry $39 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What is a keyword in GAtrends?** A word or phrase you want to watch, such as a brand, product, game or topic. GAtrends tracks it across news, search and communities and tells you when it moves far from its normal level.
- **How do I activate my license?** Press Activate on your AppSumo purchases page, enter your email on GAtrends and open the sign-in link we send you. There is no password to set.
- **Which sources does GAtrends check?** Google News, Google Trends, Wikipedia, Hacker News, Steam, GitHub and Product Hunt, for every keyword you add.
- **How does spike detection work?** Each keyword is compared with its own normal level, so a quiet term that jumps tenfold stands out while a busy one stays calm. You get an alert only when the jump is real.
- **Can I use it with Claude or ChatGPT?** Yes. Every tier includes a personal connector for your own keywords, and a public MCP server works with Claude, ChatGPT and Cursor with no key.
- **Can I change tiers later?** Yes. Upgrade or downgrade from your AppSumo purchases page and your limits update in your account automatically.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 5 | |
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

_Next: read full Q&A with `python3 qa_fetch.py gatrends` then `python3 qa_scan.py gatrends`._
