# Advino  
https://appsumo.com/products/advino/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-25T06:31:41-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Solo Lifetime at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-01-01; dates {'start_date': '2026-12-25T00:31:06.330983-06:00', 'end_date': None, 'schema_end_date': '2027-12-25T05:30:37.948787-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Solo Lifetime** $49.0 (Lifetime Deal): Team seats: 1; Slack alerts: No; Shopify matching: No; Monthly ad spend: Up to $25K; Claude access (MCP): Read, daily limits; Support: Email; White-label client portal: No
- **Studio Lifetime** $129.0 (Lifetime Deal): Team seats: 3; Slack alerts: Yes; Shopify matching: Yes; Monthly ad spend: Up to $150K; Claude access (MCP): Read; Support: Email; White-label client portal: No
- **Agency Lifetime** $249.0 (Lifetime Deal): Team seats: Unlimited; Slack alerts: Yes; Shopify matching: Yes; Monthly ad spend: Up to $500K; Claude access (MCP): Full; Support: Priority; White-label client portal: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `paid-ads-retargeting` -> capability pool `ads_mgmt` (capability-pools.md section 18)
- Owned tools in that pool (capabilities.csv): Adsby [Low] License Tier 1 x1; Adscook [Low] License Tier 2 x1; Fraud Blocker [Low] License Tier 3 x1; SpeedPPC [Low] License Tier 1 x1

### Auto-scores (0-5)
- API/webhook/MCP in tier: **5** - Entry tier lists: Claude access (MCP): Read, daily limits
- Real limits: **3** - 3/7 entry-tier items are No/0. Key: Team seats: 1; Slack alerts: No; Shopify matching: No; Monthly ad spend: Up to $25K
- Vendor health: **0** - 0 reviews; founded 2026-01
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What does Advino monitor?** The status, billing, access, spend and delivery of your Meta and TikTok ad accounts. You get an alert when something changes.
- **How often does Advino check my accounts?** Meta account status is checked every 15 minutes. Spend and performance checks use daily campaign data that syncs through the day.
- **Does Advino prevent Meta account bans?** No, Meta decides restrictions and no tool can prevent them. Advino tells you quickly when something changes, so you can act.
- **How is this different from Triple Whale?** Triple Whale is built for ecommerce attribution across many channels. Advino is built for agencies that need to watch many ad accounts and check ROAS against real orders.
- **Do I need to share my Meta password?** No, you connect through Meta's own login screen. Advino never sees your password, and you can remove its access at any time.
- **Where do alerts go?** Email on every plan, plus Slack on Studio and Agency. You can also send alerts to a Zapier webhook.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 5 | |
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

_Next: read full Q&A with `python3 qa_fetch.py advino` then `python3 qa_scan.py advino`._
