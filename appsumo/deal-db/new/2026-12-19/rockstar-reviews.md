# Rockstar Reviews  
https://appsumo.com/products/rockstar-reviews/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-19T06:32:39-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: License Tier 1 at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2018-03-01; dates {'start_date': '2026-12-18T10:19:11.681748-06:00', 'end_date': None, 'schema_end_date': '2027-12-19T05:32:38.578587-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **License Tier 1** $49.0 (Lifetime Deal): Businesses / locations: 1; Review emails we send for you: 1,000/mo; Requests from your own Gmail or Outlook: Unlimited; AI actions included: 100/mo; AI reply agents (good + bad reviews): No
- **License Tier 2** $99.0 (Lifetime Deal): Businesses / locations: 15; Review emails we send for you: 5,000/mo; Requests from your own Gmail or Outlook: Unlimited; AI actions included: 300/mo; AI reply agents (good + bad reviews): Yes
- **License Tier 3** $199.0 (Lifetime Deal): Businesses / locations: 50; Review emails we send for you: 15,000/mo; Requests from your own Gmail or Outlook: Unlimited; AI actions included: 1,000/mo; AI reply agents (good + bad reviews): Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `feedback-reviews` -> capability pool `forms_surveys` (capability-pools.md section 13)
- Owned tools in that pool (capabilities.csv): MetaSurvey [Med] Code-based x3 -> Plan 2

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions make but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 1/5 entry-tier items are No/0. Key: Businesses / locations: 1; Review emails we send for you: 1,000/mo; Requests from your own Gmail or Outlook: Unlimited; AI actions included: 100/mo
- Vendor health: **2** - 0 reviews; founded 2018-03
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **I'm not techy. Can I really set this up?** Yes. Type your business name and city, tap Check on Google to make sure it's you, and you're ready to send your first review requests. Most owners are done in about two minutes.
- **Do you hide Google from unhappy customers?** No. Google and the FTC don't allow review gating, so every customer sees the Google button. Low scores also get a private box that alerts you right away, so you can make it right first.
- **Will my emails land in spam?** Open in Gmail or Outlook sends from your own address, so it lands like any email you write, and it's unlimited. You can also let us send for you with your business name, and replies come straight to you.
- **Do I need an AI subscription?** No. Every tier includes monthly AI actions for review replies and make-it-right messages. If you want unlimited AI, add your own Anthropic, OpenAI or OpenRouter key and it's never counted.
- **Can I ask for reviews by text?** Yes. Connect Rockstar Texting in Settings, write your own text template with your customer's name and review link filled in for you, and send with one tap. You can also copy each customer's personal link and send it any way you like.
- **How do I get help?** Tap Help inside the app. Ask AI answers most questions instantly, and you can open a ticket that a real person answers, usually within a few hours (8 AM to 8 PM Central).

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 2 | |
| Real limits | 10 | 5 | |
| Vendor health | 10 | 2 | |
| Passive fit | 15 |  | |
| Bots that would use it | 5 |  | |
| Side-hustle angle | 5 |  | |
| Price/budget fit | 10 | 3 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py rockstar-reviews` then `python3 qa_scan.py rockstar-reviews`._
