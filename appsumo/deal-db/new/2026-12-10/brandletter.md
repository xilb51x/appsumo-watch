# Brandletter  
https://appsumo.com/products/brandletter/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-10T12:10:37-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Tier 1 at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-12-04; dates {'start_date': '2026-12-10T05:02:32.529152-06:00', 'end_date': None, 'schema_end_date': '2027-12-10T11:10:36.650989-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Tier 1** $49.0 (Lifetime Deal): Templates: 10,544; Exports: Unlimited; AI credits: Buy as needed; Brand kits: 1
- **Tier 2** $98.0 (Lifetime Deal): Templates: 10,544; Exports: Unlimited; AI credits: Buy as needed; Brand kits: 5
- **Tier 3** $147.0 (Lifetime Deal): Templates: 10,544; Exports: Unlimited; AI credits: Buy as needed; Brand kits: 15

### Pre-fill: overlap and gap
- AppSumo subcategory `email-marketing` -> capability pool `email_sending` (capability-pools.md section 6)
- Owned tools in that pool (capabilities.csv): SendFox [High] License Tier 1 x1; SendFox Tier 1 - Plus Exclusive x1

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions mcp but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/4 entry-tier items are No/0. Key: Templates: 10,544; Exports: Unlimited; AI credits: Buy as needed; Brand kits: 1
- Vendor health: **0** - 0 reviews; founded 2026-12
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Does Brandletter send my emails?** No. Brandletter is where you design the email. You export the HTML and send it from Mailchimp, Klaviyo, Instantly, HubSpot, Brevo or any platform that accepts HTML. Your lists, sending domain and reputation stay where they are.
- **Will the templates look right in Gmail, Outlook and Apple Mail?** Yes. Every template is built with MJML, which outputs table-based HTML with inline styles that Gmail, Outlook and Apple Mail expect, and stacks to one column on phones. The exporter also warns you when an email goes over Gmail's 102 KB clipping limit.
- **How do I use a template in Mailchimp or Klaviyo?** Edit the template, click Export, choose your platform and copy the HTML, or push it to Klaviyo or Mailchimp in one click. Merge tags are already converted.
- **Can I use the templates for client work?** Yes. Anything you export is yours to send, for your own brand or your clients'. Tiers 2 and 3 add separate brand kits and client workspaces.
- **Are AI credits included?** No, but you can still use AI. Every tier includes the MCP server, so you can connect your own Claude, Cursor or any MCP client and design emails with it, using no Brandletter credits. If you want Brandletter's built-in AI writer, buy 500 credits for $5 whenever you need them; purchased credits never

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

_Next: read full Q&A with `python3 qa_fetch.py brandletter` then `python3 qa_scan.py brandletter`._
