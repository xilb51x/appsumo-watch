# Shipyard  
https://appsumo.com/products/shipyard/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-10T12:12:20-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $100.0 (Plus price on listing: $90.0)
- Refund window: 60 days; redeem within: 60 days; max stack: 5
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 1; buyers 2
- Vendor founded: 2026-11-16; dates {'start_date': '2026-11-30T12:07:15.509195-06:00', 'end_date': None, 'schema_end_date': '2027-12-10T11:12:20.030994-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $100.0 (Lifetime Deal): Launches: 5
- **2 Codes** $200.0 (Lifetime Deal): Launches: 10
- **3 Codes** $300.0 (Lifetime Deal): Launches: 15
- **4 Codes** $400.0 (Lifetime Deal): Launches: 20
- **5 Codes** $500.0 (Lifetime Deal): Launches: Unlimited

### Pre-fill: overlap and gap
- AppSumo subcategory `apis-integrations` -> capability pool `automation_glue` (capability-pools.md section 20)
- Owned tools in that pool (capabilities.csv): Activepieces [Med] License Tier 3 x1; ZeroWork [Med (High once hosted)] License Tier 3 x1; Twidget.io [Med] Business Plan (Code-based x3 -> 3 Codes)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/mcp but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/1 entry-tier items are No/0. Key: Launches: 5
- Vendor health: **0** - 0 reviews; founded 2026-11
- Price/budget fit: **2** - Entry $100 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Where do my API keys go?** Into the keychain of your own computer, and from there straight to each provider. They are never written to a file, never put in the repo, and never sent to Shipyard's website.
- **Can it spend my money without asking?** No. The only thing a launch buys is the domain. You see the price, and nothing happens until you type 'buy'. Every launch also has a spend cap, 20 dollars unless you change it.
- **What if something fails halfway?** Fix what the message tells you and run the same command again. It carries on from where it stopped and never creates a second copy of anything.
- **Is this a boilerplate?** No. A boilerplate gives you code and leaves the day of setup to you. Shipyard does the setup: accounts wired, DNS written, keys in place. The starter it commits is deliberately small.
- **What does it not do?** It does not create your provider accounts, pass identity checks, or handle a card number. Stripe verifies your business before live payments, and you submit your own Product Hunt launch.
- **How do I undo a launch?** One command lists exactly what it will delete and waits for you to type the project name. It never deletes the domain, and it only touches DNS records it created itself.

### Top Q&A
- 2026-11-30 **Will it support custom VPS?** I usually use tools like Dokploy for self-hosting. Will they also be supported ?
  - founder: Yes!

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
| Price/budget fit | 10 | 2 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py shipyard` then `python3 qa_scan.py shipyard`._
