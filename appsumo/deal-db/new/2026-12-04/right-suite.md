# Right Suite  
https://appsumo.com/products/right-suite/

**Why in this batch:** RADAR (labs); price $49.0 -> $10.0; Plus price $44.1 -> $9.0; tiers [['Starter', 49.0], ['Growth', 98.0], ['Scale', 147.0]] -> [['20 credits', 10.0], ['60 credits', 20.0], ['100 credits', 30.0]]  
**Fetched:** 2026-12-04T06:31:40-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 20 credits at $10.0 (Plus price on listing: $9.0)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 3
- Vendor founded: 2026-01-01; dates {'start_date': '2026-12-02T07:21:52.346099-06:00', 'end_date': None, 'schema_end_date': '2027-12-04T05:23:04.271311-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **20 credits** $10.0 (Lifetime Deal): Credits (never expire): 20; Decisions tested: 7-20; Price per credit: $0.50; Best for: Your first big call
- **60 credits** $20.0 (Lifetime Deal): Credits (never expire): 60; Decisions tested: 20-60; Price per credit: $0.33; Best for: A launch
- **100 credits** $30.0 (Lifetime Deal): Credits (never expire): 100; Decisions tested: 33-100; Price per credit: $0.30; Best for: Several launches

### Pre-fill: overlap and gap
- AppSumo subcategory `surveys` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions mcp/make but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/4 entry-tier items are No/0. Key: Credits (never expire): 20; Decisions tested: 7-20; Price per credit: $0.50; Best for: Your first big call
- Vendor health: **0** - 0 reviews; founded 2026-01
- Price/budget fit: **4** - Entry $10 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What can I test with Right Suite?** Seven go-to-market calls: price, messaging, audience, positioning, channel, cold outreach and ad creative. Each one gets a verdict, the objections behind it and what to change.
- **How long does a test take?** About 20 minutes. Describe your offer and who it's for, and you get the verdict, the objections and the changes to make.
- **Can I use Right Suite inside Claude or ChatGPT?** Yes. Connect it once in Claude, ChatGPT, Cursor or VS Code, then ask something like 'test my $29 price on solo founders' right in your chat. It uses your account and credits.
- **How accurate is it?** Before launch it was tested on products with known outcomes. It called $20-$25 as the right price for ChatGPT Plus, and picked ₹399 over ₹299 for ChatGPT Go in India. OpenAI launched at exactly those prices.
- **How do credits work?** 1 code gives you 20 credits, 2 codes give you 60 and 3 codes give you 100. They never expire. Each test uses 1 to 3 credits, depending on how many AI buyers you want reacting to it. Need more later? Buy a pack on rightsuite.co, no subscription.
- **Who is Right Suite for?** Founders before traction, indie hackers who launched to silence, growth teams deciding what to change next, and agencies sharpening their offer.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 2 | |
| Real limits | 10 | 5 | |
| Vendor health | 10 | 0 | |
| Passive fit | 15 |  | |
| Bots that would use it | 5 |  | |
| Side-hustle angle | 5 |  | |
| Price/budget fit | 10 | 4 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py right-suite` then `python3 qa_scan.py right-suite`._
