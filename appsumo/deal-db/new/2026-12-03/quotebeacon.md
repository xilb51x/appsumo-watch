# QuoteBeacon  
https://appsumo.com/products/quotebeacon/

**Why in this batch:** RADAR (labs); rating None -> 5  
**Fetched:** 2026-12-03T06:32:14-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: 5.00 from 1 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 1}; questions 2; buyers 6
- Vendor founded: 2026-11-01; dates {'start_date': '2026-11-28T09:07:34.904929-06:00', 'end_date': None, 'schema_end_date': '2027-12-03T05:30:51.242589-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $49.0 (Lifetime Deal): Websites: 1; Leads per site per month: 300; Follow-up & review emails: No; White-label (no branding): No
- **2 Codes** $98.0 (Lifetime Deal): Websites: 5; Leads per site per month: 1,500; Follow-up & review emails: Yes; White-label (no branding): No
- **3 Codes** $147.0 (Lifetime Deal): Websites: 25; Leads per site per month: 5,000; Follow-up & review emails: Yes; White-label (no branding): Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `lead-capture-forms` -> capability pool `forms_surveys` (capability-pools.md section 13)
- Owned tools in that pool (capabilities.csv): MetaSurvey [Med] Code-based x3 -> Plan 2

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/mcp/webhook/zapier/make/n8n but the entry-tier list does not confirm it (unverified)
- Real limits: **3** - 2/4 entry-tier items are No/0. Key: Websites: 1; Leads per site per month: 300; Follow-up & review emails: No; White-label (no branding): No
- Vendor health: **0** - 1 reviews, 5.00 avg; founded 2026-11
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What does QuoteBeacon do?** It's a widget for trade business websites that gives visitors an instant price range in about 30 seconds based on their job details, then sends the business the visitor's name, number and job info as a lead.
- **Which platforms does it work on?** WordPress, Wix, Squarespace, Shopify or plain HTML. You copy one line of code onto your site.
- **What trades does it support?** 25 ready templates including roofing, landscaping, cleaning, painting, plumbing, electrical, HVAC, pest control, tree service, concrete, flooring, renovations, solar, moving, junk removal, pressure washing, windows, gutters, carpets, fences and decks, snow removal, appliance repair, locksmith, auto 
- **Can agencies white-label it?** Yes. Web designers can remove QuoteBeacon branding and install it on every client site under the Agency plan.
- **Is my leads data kept private?** Leads are stored in a locked, private folder that isn't accessible from the web, dashboards require a long private key, and old leads are automatically deleted after 24 months.
- **Does QuoteBeacon handle payments?** Payments go through Stripe or AppSumo, so QuoteBeacon never sees or stores card numbers.

### Top Q&A
- 2026-11-30 **Can a QuoteBeacon estimator display Brazilian reais?** I like that a contractor can name their own services and set a price range for each one. Can a Brazilian contractor show estimates in reais, with values formatted like R$ 1.250,00, in the current estimator?
  - founder: Thanks for the great question! Today the estimator shows prices in CAD or USD, and EUR and GBP are coming next. Brazilian reais with R$ 1.250,00 formatting isn't available in the current estimator. Great idea though, I'm checking this and will reply here shortly. In the meantime, you can still name your own services and set your own price ranges. M
- 2026-11-28 **Currency and Own Custom Service/Trade Options** 1. It appears that only USD and CAD are currently supported. Would it be possible to add more currency options, particularly EUR and GBP? 2. Could you also add a feature that allows us to input our own custom services or trades?
  - founder: Hi LinkJomo, thanks for the great questions! 1. Currency: right now each estimator can show CAD or USD. EUR and GBP are a quick addition, and I'm adding them this week. I'll post an update here as soon as they're live. 2. Your own services: yes, you can already do this. On your account page, click "Edit your services and prices" and name each servi

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 2 | |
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

_Next: read full Q&A with `python3 qa_fetch.py quotebeacon` then `python3 qa_scan.py quotebeacon`._
