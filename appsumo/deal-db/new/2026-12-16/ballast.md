# Ballast  
https://appsumo.com/products/ballast/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-16T06:31:25-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Lifetime Plan at $199.0 (Plus price on listing: $179.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 1
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-10-16; dates {'start_date': '2026-12-16T03:03:48.428380-06:00', 'end_date': None, 'schema_end_date': '2027-12-16T05:31:24.573736-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Lifetime Plan** $199.0 (Lifetime Deal): Workspace: 1; Emails per month: 50,000; Active contacts: 25,000; Connected mailboxes: 50; Team seats: Unlimited; Automated warmup: Yes; Inbox placement tests: 2 / day; DNS & domain health: Yes; Unibox & deal pipeline: Yes; A/B sequence builder: Yes; MCP, REST API, webhooks: Yes; AI features (BYOK): OpenAI / Gemini; Local business leads: OSM + BYOK

### Pre-fill: overlap and gap
- AppSumo subcategory `email-marketing` -> capability pool `email_sending` (capability-pools.md section 6)
- Owned tools in that pool (capabilities.csv): SendFox [High] License Tier 1 x1; SendFox Tier 1 - Plus Exclusive x1

### Auto-scores (0-5)
- API/webhook/MCP in tier: **5** - Entry tier lists: MCP, REST API, webhooks: Yes
- Real limits: **5** - 0/13 entry-tier items are No/0. Key: Workspace: 1; Emails per month: 50,000; Active contacts: 25,000; Connected mailboxes: 50
- Vendor health: **0** - 0 reviews; founded 2026-10
- Price/budget fit: **0** - Entry $199 vs ~$100 November discretionary (no business tool budget); refund 60 days — over budget

### FAQ (first 6)
- **Why do you charge per email, not per mailbox or seat?** Your emails leave from your own mailboxes, so an extra mailbox or teammate costs Ballast almost nothing. The plan only counts emails sent a month and active contacts; leads that finished, replied, bounced or unsubscribed don't count.
- **Which mailboxes can I connect?** Google Workspace and Gmail with an app password, Microsoft 365 and Outlook.com with Microsoft sign-in, and any other provider over SMTP and IMAP. You can also import mailboxes bought from Zapmail, InboxKit, Mailforge, Infraforge or Primeforge. A new workspace sends up to 1,000 emails a day for its f
- **Can I bring my leads from Instantly or Smartlead?** Yes. Connect Instantly, Smartlead or Lemlist with your own API key and import a list or campaign, or export a CSV. Custom fields carry over and unsubscribed leads stay suppressed.
- **Can my AI run it?** Yes. Every action in the app is also a tool on the Ballast MCP server. Ballast is in Claude's connector directory and ChatGPT's app directory. Sending, replying, importing and deleting need a confirming call before anything happens.
- **Is there a free trial?** No. A card is required because free cold email accounts attract people who burn the shared sending network. The domain checker is free with no signup, and you can get a full refund within 3 days of a charge.
- **Where is my data, and who sees it?** Ballast is hosted in the EU. Your lists, copy and replies stay in your workspace and are never sold or used to train models. You can export leads to CSV anytime, and an unpaid workspace is deleted 30 days after it ends.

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
| Price/budget fit | 10 | 0 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py ballast` then `python3 qa_scan.py ballast`._
