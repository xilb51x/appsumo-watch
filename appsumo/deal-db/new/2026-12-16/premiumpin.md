# PremiumPin  
https://appsumo.com/products/premiumpin/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-16T00:09:15-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Lifetime at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 1
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 1
- Vendor founded: 2026-02-24; dates {'start_date': '2026-12-15T12:08:26.123235-06:00', 'end_date': None, 'schema_end_date': '2027-12-15T23:09:15.344543-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Lifetime** $49.0 (Lifetime Deal): Exported rows: 20,000 per month; Rows per export: Up to 5,000; Searches and lookups: Unlimited; US parcel records: 138M+ across 2,492 counties; Web search and CSV export: Yes; HTTPS API: Yes; MCP for Claude and agents: Yes; Google sign-in: Yes; Updates: Included for life

### Pre-fill: overlap and gap
- AppSumo subcategory `sales-outreach` -> capability pool `lead_data` (capability-pools.md section 8)
- Owned tools in that pool (capabilities.csv): Influencify [Low] License Tier 1 x1; LeadRocks [Low] Code-based x1 -> 1 Code

### Auto-scores (0-5)
- API/webhook/MCP in tier: **5** - Entry tier lists: HTTPS API: Yes; MCP for Claude and agents: Yes
- Real limits: **5** - 0/9 entry-tier items are No/0. Key: Exported rows: 20,000 per month; Rows per export: Up to 5,000; Searches and lookups: Unlimited; US parcel records: 138M+ across 2,492 counties
- Vendor health: **0** - 0 reviews; founded 2026-02
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Is this really lifetime access?** Yes. Pay $49 once and keep access for life, including updates.
- **How many rows can I export?** 20,000 exported rows per month. The allowance resets each month, and searches and lookups are unlimited.
- **What data do I get?** US government parcel records, including owner names and mailing addresses where the county holds them. Phone numbers and emails are not included.
- **Does it work with Claude?** Yes. Add PremiumPin as an MCP server in Claude, or use the HTTPS API.
- **How many rows come in one export?** Up to 5,000 rows per export.
- **Can I use the lists for direct mail?** Yes, for your own business mailings. Reselling bulk records or building a competing database is not allowed.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 5 | |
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

_Next: read full Q&A with `python3 qa_fetch.py premiumpin` then `python3 qa_scan.py premiumpin`._
