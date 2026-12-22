# Zippwin  
https://appsumo.com/products/zippwin/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-22T06:32:20-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Starter at $59.0 (Plus price on listing: $53.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-12-21; dates {'start_date': '2026-12-21T05:47:03.929402-06:00', 'end_date': None, 'schema_end_date': '2027-12-22T05:32:20.372148-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Starter** $59.0 (Lifetime Deal): Active campaigns: 3; New leads/month: 1,000; AI credits/month: 20; Client workspaces: 3; Slot, quiz, memory match: No; White label: No; Custom domains: No; Client reports: No
- **Growth** $119.0 (Lifetime Deal): Active campaigns: 15; New leads/month: 5,000; AI credits/month: 60; Client workspaces: 5; Slot, quiz, memory match: Yes; White label: No; Custom domains: No; Client reports: No
- **Agency** $199.0 (Lifetime Deal): Active campaigns: Unlimited; New leads/month: 25,000; AI credits/month: 200; Client workspaces: 10; Slot, quiz, memory match: Yes; White label: Yes; Custom domains: Yes; Client reports: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `lead-capture-forms` -> capability pool `forms_surveys` (capability-pools.md section 13)
- Owned tools in that pool (capabilities.csv): MetaSurvey [Med] Code-based x3 -> Plan 2

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions webhook but the entry-tier list does not confirm it (unverified)
- Real limits: **3** - 4/8 entry-tier items are No/0. Key: Active campaigns: 3; New leads/month: 1,000; AI credits/month: 20; Client workspaces: 3
- Vendor health: **0** - 0 reviews; founded 2026-12
- Price/budget fit: **3** - Entry $59 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Is it free to try?** Yes. Every new account starts with a 14-day free trial, no credit card needed. Build a campaign, preview every game and see how it works before you pay.
- **Do I need to code?** No. You describe your business, edit the draft in the builder and paste one script tag, or share a hosted link.
- **Does it slow my site?** No. The widget loads after your page has finished loading and runs inside a Shadow DOM, so it stays small and isolated.
- **Are the odds fair?** Yes. The server picks every result using the odds you set and the stock you have left. Players cannot change the outcome in their browser.
- **How do QR vouchers work?** Each winner gets one unique voucher code and QR code. Staff open the staff page with a PIN, scan the QR with a phone camera and mark the voucher as used. A voucher can only be used once.
- **Where do leads go?** Every lead lands in your Zippwin dashboard with the prize they won and whether it has been redeemed. You can export them, or send them to Mailchimp, Google Sheets or a webhook.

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

_Next: read full Q&A with `python3 qa_fetch.py zippwin` then `python3 qa_scan.py zippwin`._
