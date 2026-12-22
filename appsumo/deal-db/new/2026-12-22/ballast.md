# Ballast  
https://appsumo.com/products/ballast/

**Why in this batch:** RADAR (labs); price $199.0 -> $299.0; Plus price $179.1 -> $269.1; tiers [['Lifetime Plan', 199.0]] -> [['Lifetime Starter', 299.0], ['Lifetime Growth', 499.0], ['Lifetime Pro', 799.0]]  
**Fetched:** 2026-12-22T06:31:45-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Lifetime Starter at $299.0 (Plus price on listing: $269.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 2
- Vendor founded: 2026-10-16; dates {'start_date': '2026-12-16T03:03:48.428380-06:00', 'end_date': None, 'schema_end_date': '2027-12-22T05:31:44.871140-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Lifetime Starter** $299.0 (Lifetime Deal): Workspace: 1; Emails per month: 20,000; Active contacts: 10,000; Connected mailboxes: 15; Team seats: Unlimited; Inbox placement tests: 2/day, up to 5 mailboxes per test
- **Lifetime Growth** $499.0 (Lifetime Deal): Workspace: 1; Emails per month: 50,000; Active contacts: 25,000; Connected mailboxes: 30; Team seats: Unlimited; Inbox placement tests: 2/day, up to 5 mailboxes per test
- **Lifetime Pro** $799.0 (Lifetime Deal): Workspace: 1; Emails per month: 125,000; Active contacts: 50,000; Connected mailboxes: 60; Team seats: Unlimited; Inbox placement tests: 2/day, up to 5 mailboxes per test

### Pre-fill: overlap and gap
- AppSumo subcategory `email-marketing` -> capability pool `email_sending` (capability-pools.md section 6)
- Owned tools in that pool (capabilities.csv): SendFox [High] License Tier 1 x1; SendFox Tier 1 - Plus Exclusive x1

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/mcp/webhook but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/6 entry-tier items are No/0. Key: Workspace: 1; Emails per month: 20,000; Active contacts: 10,000; Connected mailboxes: 15
- Vendor health: **0** - 0 reviews; founded 2026-10
- Price/budget fit: **0** - Entry $299 vs ~$100 November discretionary (no business tool budget); refund 60 days — over budget

### FAQ (first 6)
- **What counts toward my plan?** Emails sent a month, active contacts and connected mailboxes. Team seats are unlimited, and warmup emails don't use your monthly quota. Leads that finished, replied, bounced or unsubscribed don't count as active contacts.
- **Which mailboxes can I connect?** Google Workspace and Gmail with an app password, Microsoft 365 and Outlook.com with Microsoft sign-in, and any other provider over SMTP and IMAP. You can also import mailboxes bought from Zapmail, InboxKit, Mailforge, Infraforge or Primeforge. A new workspace sends up to 1,000 emails a day for its f
- **Can I bring my leads from Instantly or Smartlead?** Yes. Connect Instantly, Smartlead or Lemlist with your own API key and import a list or campaign, or export a CSV. Custom fields carry over and unsubscribed leads stay suppressed.
- **Can my AI run it?** Yes. Almost everything you do in the app is also a tool on the Ballast MCP server; billing, API keys and connecting integrations stay in the dashboard. Ballast is in Claude's connector directory and ChatGPT's app directory. Sending, replying, importing and deleting need a confirming call before anyt
- **Is there a free trial?** No, but AppSumo's 60-day refund applies to every Lifetime plan. You can also check your domain for free on ballast.to/check, with no signup.
- **Where is my data, and who sees it?** Ballast is hosted in the EU. Your lists, copy and replies stay in your workspace and are never sold or used to train models. You can export your leads to CSV anytime.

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
| Price/budget fit | 10 | 0 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py ballast` then `python3 qa_scan.py ballast`._
