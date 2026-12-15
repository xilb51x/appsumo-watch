# Intray  
https://appsumo.com/products/intray/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-15T03:50:40-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $15.0 (Plus price on listing: $13.5)
- Refund window: 60 days; redeem within: 60 days; max stack: 1
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 1; buyers 4
- Vendor founded: 2026-11-02; dates {'start_date': '2026-12-14T14:35:21.759660-06:00', 'end_date': None, 'schema_end_date': '2027-12-15T02:50:39.552815-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $15.0 (Lifetime Deal): Lifetime access to Intray: Yes; Unified inbox (any IMAP): Yes; Bring your own AI: Yes; Local MCP server: Yes; Calendar + Notion plugins: Yes; Future updates: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `email-inbox-management` -> capability pool `email_aliases` (capability-pools.md section 7)
- Owned tools in that pool (capabilities.csv): ProxiedMail [Med] Code-based x1 -> Plus Plan; Shroud.email [Med] Code-based x1; Mutant Mail [Low] Code-based x2; Paced Email [Low] Code-based x1 -> Single

### Auto-scores (0-5)
- API/webhook/MCP in tier: **5** - Entry tier lists: Local MCP server: Yes
- Real limits: **5** - 0/6 entry-tier items are No/0. Key: Lifetime access to Intray: Yes; Unified inbox (any IMAP): Yes; Bring your own AI: Yes; Local MCP server: Yes
- Vendor health: **0** - 0 reviews; founded 2026-11
- Price/budget fit: **4** - Entry $15 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Which email providers does Intray work with?** Gmail, Outlook and Microsoft 365, iCloud, Yahoo, Fastmail and any other IMAP host, connected with an app password.
- **Does my mail go through Intray's servers?** No. Intray connects from your computer straight to your provider over TLS, and AI requests go only to the provider you pick.
- **Do I need an AI subscription to use Intray?** No. AI is optional; when you want it, use your own OpenAI, Anthropic or Google key, a CLI login like Grok or Claude Code, or a free local Ollama model.
- **Which platforms does it run on?** Windows 10 (22H2) and Windows 11 today. A macOS build for Apple Silicon is in progress.
- **Can Cursor or Claude read my mail?** Only if you turn on the local MCP server, which listens on 127.0.0.1, needs a per-install token, and offers search, read thread and list accounts tools.
- **Is Intray open source?** Yes. The code is on GitHub under GPL-3.0, so you can read exactly what the app does with your mail.

### Top Q&A
- 2026-12-15 **Why are you copying tools from AS?** It is unacceptable that you have completely copied another similar tool available on AS. You have duplicated their code, their design, features, and even the way your app works is exactly the same as theirs. Why?
  - founder: Hi Wonka, We appreciate your concern. However, our app and features are an original idea and were built from scratch; therefore, they are not a copy or duplicate of anyone's code or design.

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
| Price/budget fit | 10 | 4 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py intray` then `python3 qa_scan.py intray`._
