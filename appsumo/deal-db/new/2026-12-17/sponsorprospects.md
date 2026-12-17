# SponsorProspects  
https://appsumo.com/products/sponsorprospects/

**Why in this batch:** RADAR (labs); rating None -> 5  
**Fetched:** 2026-12-17T06:31:50-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $99.0 (Plus price on listing: $89.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 1
- Rating: 5.00 from 1 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 1}; questions 0; buyers 2
- Vendor founded: 2026-11-12; dates {'start_date': '2026-11-30T12:13:04.638651-06:00', 'end_date': None, 'schema_end_date': '2027-12-17T05:31:49.918673-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $99.0 (Lifetime Deal): Sponsor & funder search: Yes; Public contact details: Yes; Saved leads & outreach: Yes; Monthly search credits: 125

### Pre-fill: overlap and gap
- AppSumo subcategory `sales-outreach` -> capability pool `lead_data` (capability-pools.md section 8)
- Owned tools in that pool (capabilities.csv): Influencify [Low] License Tier 1 x1; LeadRocks [Low] Code-based x1 -> 1 Code

### Auto-scores (0-5)
- API/webhook/MCP in tier: **0** - No API, webhook or MCP mentioned for this deal
- Real limits: **5** - 0/4 entry-tier items are No/0. Key: Monthly search credits: 125
- Vendor health: **0** - 1 reviews, 5.00 avg; founded 2026-11
- Price/budget fit: **2** - Entry $99 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Is SponsorProspects a grant database?** No. SponsorProspects is a fundraising prospect discovery tool. It helps nonprofits identify foundations and businesses worth researching and approaching, and is not designed to replace dedicated grant databases or confirm open grant competitions.
- **Does finding a foundation mean I qualify for its grants?** No. A potential match does not guarantee eligibility, an open application, or funding. Always review the foundation's current guidelines before contacting or applying.
- **Can SponsorProspects help me find corporate sponsors?** Yes. You can research businesses that may be suitable for sponsorship, corporate partnerships, or in-kind support. A search result does not mean a business has agreed to provide support.
- **Can I use it for programs as well as fundraising events?** Yes. You can research potential partners for ongoing programs, organizational initiatives, fundraising campaigns, and events.
- **Is SponsorProspects suitable for nonprofit consultants?** Yes. It is designed to help professionals organize prospect research across different organizations, programs, and events.
- **Does SponsorProspects guarantee funding?** No. Fundraising still requires research, relationship building, outreach, and strong proposals. SponsorProspects helps with identifying and organizing potential partners.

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
| Price/budget fit | 10 | 2 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py sponsorprospects` then `python3 qa_scan.py sponsorprospects`._
