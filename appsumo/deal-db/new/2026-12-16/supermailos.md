# SuperMailOS  
https://appsumo.com/products/supermailos/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-16T15:24:07-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Pro — Lifetime at $99.0 (Plus price on listing: $89.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 2
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 1
- Vendor founded: 2026-08-01; dates {'start_date': '2026-12-16T11:21:07.769736-06:00', 'end_date': None, 'schema_end_date': '2027-12-16T14:04:50.792742-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Pro — Lifetime** $99.0 (Lifetime Deal): Custom domains: 3 domains; Storage per mailbox: 10 GB
- **Business — Lifetime** $199.0 (Lifetime Deal): Custom domains: Unlimited; Storage per mailbox: 30 GB

### Pre-fill: overlap and gap
- AppSumo subcategory `email-inbox-management` -> capability pool `email_aliases` (capability-pools.md section 7)
- Owned tools in that pool (capabilities.csv): ProxiedMail [Med] Code-based x1 -> Plus Plan; Shroud.email [Med] Code-based x1; Mutant Mail [Low] Code-based x2; Paced Email [Low] Code-based x1 -> Single

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/mcp/webhook but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/2 entry-tier items are No/0. Key: Custom domains: 3 domains; Storage per mailbox: 10 GB
- Vendor health: **0** - 0 reviews; founded 2026-08
- Price/budget fit: **2** - Entry $99 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Do I have to transfer my domain?** No. Your domain stays with your current registrar. Connect its email records through the supported DNS providers, or follow the records shown for manual setup. SuperMailOS hosts your mail without requiring a domain transfer.
- **Can I keep using Apple Mail, Outlook, or Thunderbird?** Yes. SuperMailOS supports IMAP and SMTP, so you can connect compatible email apps such as Apple Mail, Outlook, and Thunderbird. You can also use the SuperMailOS web inbox.
- **What is the difference between a mailbox and an alias?** A mailbox stores mail for a person or team. An alias is another address, such as billing@ or hello@, that routes mail into a mailbox. SuperMailOS includes unlimited aliases, so you can organize business addresses without paying for each alias.
- **How is SuperMailOS different from Google Workspace?** SuperMailOS focuses on custom-domain business email for people running multiple brands. It brings those domains into one inbox with unlimited aliases, shared mailboxes, and email workflow tools. Google Workspace also includes a broader document, spreadsheet, and meeting suite; SuperMailOS is built a
- **Can my app or AI assistant connect to SuperMailOS?** Yes. The MCP server is live. Connect Claude or ChatGPT by signing in, or Claude Code, Codex and Cursor with a key. Your assistant can search, read and draft mail, and sending is a separate permission you choose to grant. The REST API and webhooks connect your own code, using scoped API keys that you
- **Are there iPhone and Android apps?** Yes. The SuperMailOS apps for iPhone and Android are on the App Store and Google Play. You can also use the web inbox, or a compatible mobile email app connected through IMAP and SMTP.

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
| Price/budget fit | 10 | 2 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py supermailos` then `python3 qa_scan.py supermailos`._
