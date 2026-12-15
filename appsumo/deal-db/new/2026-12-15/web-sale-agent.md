# WebSale Agent  
https://appsumo.com/products/web-sale-agent/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-15T03:51:10-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Mini at $25.0 (Plus price on listing: $22.5)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2016-02-11; dates {'start_date': '2026-12-14T23:25:29.125965-06:00', 'end_date': None, 'schema_end_date': '2027-12-15T02:50:41.318762-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Mini** $25.0 (Lifetime Deal): Messages/mo: 500; Website Agent: 1; Custom FAQs: 8; ROI dashboard: No; Dedicated Account Manager: No
- **Medium** $49.0 (Lifetime Deal): Messages/mo: 2000 +; Website Agent: 1; Custom FAQs: 13; ROI dashboard: Yes; Dedicated Account Manager: No
- **Large** $99.0 (Lifetime Deal): Messages/mo: 10000 +; Website Agent: 1; Custom FAQs: 18; ROI dashboard: Yes; Dedicated Account Manager: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `chatbots` -> capability pool `ai_chat_agents` (capability-pools.md section 21)
- Owned tools in that pool (capabilities.csv): Pickaxe [Med] License Tier 2 x1; NeuroBlock [High] Code-based x3 -> 3 Codes

### Auto-scores (0-5)
- API/webhook/MCP in tier: **0** - No API, webhook or MCP mentioned for this deal
- Real limits: **3** - 2/5 entry-tier items are No/0. Key: Messages/mo: 500; Website Agent: 1; Custom FAQs: 8; ROI dashboard: No
- Vendor health: **2** - 0 reviews; founded 2016-02
- Price/budget fit: **4** - Entry $25 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **How long does it take to set up the AI agent?** Most websites are live in under 5 minutes. Paste your URL, the AI trains on your content automatically, then you copy one line of JavaScript into your site. No developer required.
- **Does the website chatbot work on my platform?** Yes. It installs with a single embed snippet and works on WordPress, Webflow, Shopify, Wix, Squarespace, and any custom website.
- **How does the AI chatbot capture leads?** It detects buying intent during the conversation and naturally collects names, emails and phone numbers before the visitor leaves. Each lead is emailed to you instantly and can be booked straight into your calendar.
- **Can I customize the agent's behavior and branding?** Yes. Set your brand colors, upload your logo, and add custom instructions, prompts and FAQs in plain English. On the Large plan you can fully white-label the widget as your own.
- **Can a visitor talk to a real person instead of the AI?** Yes. When a visitor asks for a human, or the conversation needs one, the agent hands the chat off to your team live.
- **What happens if no one is available to take over the chat?** Nothing gets lost. If your team is offline, the agent collects the visitor's contact details and turns the conversation into a support ticket so you can follow up later.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 0 | |
| Real limits | 10 | 3 | |
| Vendor health | 10 | 2 | |
| Passive fit | 15 |  | |
| Bots that would use it | 5 |  | |
| Side-hustle angle | 5 |  | |
| Price/budget fit | 10 | 4 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py web-sale-agent` then `python3 qa_scan.py web-sale-agent`._
