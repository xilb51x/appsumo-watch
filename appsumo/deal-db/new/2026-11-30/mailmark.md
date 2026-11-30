# Mailmark  
https://appsumo.com/products/mailmark/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-11-30T13:11:32-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-02-01; dates {'start_date': '2026-11-30T11:53:09.359696-06:00', 'end_date': None, 'schema_end_date': '2027-11-30T12:05:27.114497-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $49.0 (Lifetime Deal): Emails/month: 2,000; Contacts: 1,000; Custom domains: 1; Mailboxes: 3; Verifications/month: 250
- **2 Codes** $98.0 (Lifetime Deal): Emails/month: 10,000; Contacts: 5,000; Custom domains: 3; Mailboxes: Unlimited; Verifications/month: 1,000
- **3 Codes** $147.0 (Lifetime Deal): Emails/month: 25,000; Contacts: 15,000; Custom domains: 10; Mailboxes: Unlimited; Verifications/month: 2,500

### Pre-fill: overlap and gap
- AppSumo subcategory `email-marketing` -> capability pool `email_sending` (capability-pools.md section 6)
- Owned tools in that pool (capabilities.csv): SendFox [High] License Tier 1 x1; SendFox Tier 1 - Plus Exclusive x1

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/mcp but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/5 entry-tier items are No/0. Key: Emails/month: 2,000; Contacts: 1,000; Custom domains: 1; Mailboxes: 3
- Vendor health: **0** - 0 reviews; founded 2026-02
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What is Mailmark?** Mailmark is an all-in-one email platform that lets developers manage domains, mailboxes, inboxes, and campaigns for every product they run from a single dashboard.
- **Can I use my own custom domain?** Yes. Mailmark walks you through DNS setup for each product domain, including MX, SPF, DKIM, and DMARC, with auto-verification.
- **How many mailboxes can I create?** One code includes 3 mailboxes, and stacking 2 or more codes gives you unlimited mailboxes across all your domains.
- **What campaign features are included?** Mail merge, dynamic fields, automated multi-stage follow-up sequences, and real-time analytics for opens, clicks, replies, and bounces.
- **Can I send email from my own app?** Yes, using one API key per domain plus the typed mailmark-sdk package for TypeScript and JavaScript, for both transactional and campaign sends.
- **Can I manage Mailmark from Claude?** Yes, Mailmark has a Claude connector (MCP) so you can manage mailboxes and sends by asking Claude directly.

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

_Next: read full Q&A with `python3 qa_fetch.py mailmark` then `python3 qa_scan.py mailmark`._
