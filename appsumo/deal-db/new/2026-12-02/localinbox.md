# LocalInbox  
https://appsumo.com/products/localinbox/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-02T04:15:13-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 licence key at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-10-09; dates {'start_date': '2026-12-02T01:55:22.037356-06:00', 'end_date': None, 'schema_end_date': '2027-12-02T03:06:48.269997-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 licence key** $49.0 (Lifetime Deal): Licence keys: 1; Devices in total: 5
- **3 licence keys** $129.0 (Lifetime Deal): Licence keys: 3; Devices in total: 15
- **10 licence keys** $279.0 (Lifetime Deal): Licence keys: 10; Devices in total: 50

### Pre-fill: overlap and gap
- AppSumo subcategory `email-inbox-management` -> capability pool `email_aliases` (capability-pools.md section 7)
- Owned tools in that pool (capabilities.csv): ProxiedMail [Med] Code-based x1 -> Plus Plan; Shroud.email [Med] Code-based x1; Mutant Mail [Low] Code-based x2; Paced Email [Low] Code-based x1 -> Single

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions mcp but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/2 entry-tier items are No/0. Key: Licence keys: 1; Devices in total: 5
- Vendor health: **0** - 0 reviews; founded 2026-10
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What is LocalInbox?** LocalInbox is a native Mac email app for Gmail, iCloud and any IMAP account, also on iPhone, iPad, Windows and Linux. It sorts, summarises and drafts replies on your device, with Apple's on-device model or a model you run in Ollama or LM Studio, so no AI cloud reads your mail unless you connect one 
- **How is LocalInbox different from Apple Mail?** Apple Mail is free and built into macOS, and both apps keep your mail between your Mac and your provider. LocalInbox adds a To Reply mailbox, Ask your mailbox with cited sources, phishing warnings that explain why, search inside image and PDF attachments, and Send Later and snooze that work while th
- **Is this a one-time payment?** Yes. You pay once on AppSumo and keep LocalInbox for good, with every future update. Each licence key works on up to five devices: Mac, iPhone, iPad, Windows or Linux.
- **Can I try it first?** Yes. LocalInbox is free for 7 days with every feature, and there's no sign-up or card. When the trial ends, enter a licence key in the app.
- **How many devices can I use it on?** Up to five per licence key: Mac, Windows or Linux PC, iPhone or iPad, all with the same key. The 3-key and 10-key tiers give each person their own key.
- **Which AI does LocalInbox use, and where does it run?** Apple's on-device model (Apple Intelligence), on your Mac. Sorting is done by fast local rules first; the model only files mail into categories you describe and double-checks suspected phishing. A model server like Ollama or LM Studio can write summaries instead, or your own Claude or OpenAI key.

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

_Next: read full Q&A with `python3 qa_fetch.py localinbox` then `python3 qa_scan.py localinbox`._
