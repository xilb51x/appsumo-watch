# Stamposa  
https://appsumo.com/products/stamposa/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-10T12:12:31-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $9.0 (Plus price on listing: $8.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: 5.00 from 2 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 2}; questions 0; buyers 2
- Vendor founded: 2026-08-22; dates {'start_date': '2026-12-07T10:14:08.519625-06:00', 'end_date': None, 'schema_end_date': '2027-12-10T11:12:31.195112-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $9.0 (Lifetime Deal): Customers: Unlimited; Staff devices: 2; Managers: 1; Wallet broadcasts/month: 2; Live campaigns: 1; Analytics history: 7 days; Custom card look & image: No; "Powered by Stamposa" badge removed: No
- **2 Codes** $18.0 (Lifetime Deal): Customers: Unlimited; Staff devices: 5; Managers: 3; Wallet broadcasts/month: 30; Live campaigns: 1; Analytics history: 90 days; Custom card look & image: Yes; "Powered by Stamposa" badge removed: Yes
- **3 Codes** $27.0 (Lifetime Deal): Customers: Unlimited; Staff devices: 15; Managers: Unlimited; Wallet broadcasts/month: Unlimited; Live campaigns: 1; Analytics history: 90 days; Custom card look & image: Yes; "Powered by Stamposa" badge removed: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `client-management` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions make but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 2/8 entry-tier items are No/0. Key: Customers: Unlimited; Staff devices: 2; Managers: 1; Wallet broadcasts/month: 2
- Vendor health: **0** - 2 reviews, 5.00 avg; founded 2026-08
- Price/budget fit: **4** - Entry $9 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Do customers need to download an app?** No. Customers join by scanning a QR code and confirming their email with a one-time code, and the card lives in their browser or in Apple/Google Wallet.
- **How do staff add stamps?** Staff sign in on their own phone with their email and password, then scan the customer's QR code or search by phone, name, or code, and tap once to add a stamp.
- **Can mistakes be undone?** Yes, staff have a 60-second window to undo a stamp, and managers have 15 minutes.
- **Do I own my customer data?** Yes, you can export your full customer list and visit history to CSV at any time.
- **What are wallet broadcasts?** A message you push straight to your customers' Apple and Google Wallet passes. It lands on their lock screen, with no SMS cost and no app to install.
- **How do I add managers?** Go to Staff, click Add staff and pick the Manager role, or click Make manager on an existing staff member. Managers see team stats and can undo stamps for 15 minutes. 1 code includes 1 manager, 2 codes include 3, and 3 codes include unlimited managers. The Staff page shows how many you are using.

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

_Next: read full Q&A with `python3 qa_fetch.py stamposa` then `python3 qa_scan.py stamposa`._
