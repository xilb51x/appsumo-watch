# LinScrape  
https://appsumo.com/products/linscrape/

**Why in this batch:** RADAR (labs); price $97.0 -> $49.0; Plus price $87.3 -> $44.1; tiers [['Lifetime', 97.0]] -> [['Lifetime', 49.0]]  
**Fetched:** 2026-12-25T06:31:51-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Lifetime at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 1
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-12-11; dates {'start_date': '2026-12-13T09:09:25.483532-06:00', 'end_date': None, 'schema_end_date': '2027-12-25T05:31:51.514983-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Lifetime** $49.0 (Lifetime Deal): Exports/month: Unlimited; List saves/month: Unlimited; Support: Priority Email; Browsers: Chrome & Edge

### Pre-fill: overlap and gap
- AppSumo subcategory `sales-outreach` -> capability pool `lead_data` (capability-pools.md section 8)
- Owned tools in that pool (capabilities.csv): Influencify [Low] License Tier 1 x1; LeadRocks [Low] Code-based x1 -> 1 Code

### Auto-scores (0-5)
- API/webhook/MCP in tier: **0** - No API, webhook or MCP mentioned for this deal
- Real limits: **5** - 0/4 entry-tier items are No/0. Key: Exports/month: Unlimited; List saves/month: Unlimited; Support: Priority Email; Browsers: Chrome & Edge
- Vendor health: **0** - 0 reviews; founded 2026-12
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Do I need a Sales Navigator subscription?** Yes. LinScrape works with your existing LinkedIn Sales Navigator account in Google Chrome or Microsoft Edge, and only sees what your account can already see.
- **Is it safe for my LinkedIn account?** LinScrape works one page at a time in your own session, at a human pace, with no clicks on your screen, and it stops automatically on rate limits, sign-in prompts, security checks or LinkedIn warnings. We recommend keeping to 2,500 exports a day in total.
- **How many leads can I export per day safely?** We recommend up to 2,500 exports a day in total, across all searches and lists. That's one full Sales Navigator search, keeping activity well clear of LinkedIn restrictions. Pro has no hard daily cap.
- **What is Save to list?** Save to list adds every lead or company from a search into one of your Sales Navigator lists, page by page. Type an existing list name or a new one and LinScrape creates it. Lead lists hold up to 2,500 leads, company lists up to 1,000 companies.
- **What's included in the Free plan?** 1,000 exports and 1,000 list saves every month, for both lead and company searches, in CSV or JSON, with export history saved in your account. No card needed.
- **How do I export leads from Sales Navigator to CSV or Excel?** Install LinScrape, open any lead or company search, choose the pages you want and click Export CSV. The file opens straight in Excel or Google Sheets and imports into HubSpot, Salesforce or Pipedrive.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 0 | |
| Real limits | 10 | 5 | |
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

_Next: read full Q&A with `python3 qa_fetch.py linscrape` then `python3 qa_scan.py linscrape`._
