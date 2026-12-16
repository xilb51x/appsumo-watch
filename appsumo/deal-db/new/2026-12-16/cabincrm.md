# CabinCRM  
https://appsumo.com/products/cabincrm/

**Why in this batch:** RADAR (labs); rating None -> 5  
**Fetched:** 2026-12-16T06:31:26-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: License Tier 1 at $39.0 (Plus price on listing: $35.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: 5.00 from 1 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 1}; questions 0; buyers 1
- Vendor founded: 2026-11-02; dates {'start_date': '2026-12-14T12:39:49.105079-06:00', 'end_date': None, 'schema_end_date': '2027-12-16T05:31:25.615864-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **License Tier 1** $39.0 (Lifetime Deal): Active Macs: 2 Macs
- **License Tier 2** $79.0 (Lifetime Deal): Active Macs: 5 Macs
- **License Tier 3** $129.0 (Lifetime Deal): Active Macs: 10 Macs

### Pre-fill: overlap and gap
- AppSumo subcategory `crm` -> capability pool `lead_data` (capability-pools.md section 8)
- Owned tools in that pool (capabilities.csv): Influencify [Low] License Tier 1 x1; LeadRocks [Low] Code-based x1 -> 1 Code

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions mcp but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/1 entry-tier items are No/0. Key: Active Macs: 2 Macs
- Vendor health: **0** - 1 reviews, 5.00 avg; founded 2026-11
- Price/budget fit: **3** - Entry $39 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Is any of my data uploaded?** No. Your CRM is one file on your Mac and nothing syncs. The app goes online only to check its license and look for updates, and neither carries your data. If you connect an AI key, the assistant sends that provider only what it looks up to answer your question.
- **Does it work offline?** Yes. Everything except the AI assistant works with no connection at all.
- **Which Macs does it run on?** Any Mac with macOS 13 Ventura or later, Apple silicon or Intel. Light and dark follow your Mac.
- **Can I bring my contacts from another CRM?** Yes. Export a CSV from the old one and import it: HubSpot, Pipedrive and Google Contacts exports are recognised, duplicates are caught on the way in, and Apple Contacts vCards work too.
- **Is it for teams?** It's built for one person running a business, on their own Macs. There's no shared server to set up.
- **Is this a subscription?** No. You pay once on AppSumo and nothing renews. The app keeps working for good and you get every future update.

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
| Price/budget fit | 10 | 3 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py cabincrm` then `python3 qa_scan.py cabincrm`._
