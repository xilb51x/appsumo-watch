# EmailFast  
https://appsumo.com/products/emailfast/

**Why in this batch:** RADAR (labs); price $49.0 -> $9.0; Plus price $44.1 -> $8.1; tiers [['1 Code', 49.0]] -> [['1 Code', 9.0]]  
**Fetched:** 2026-12-10T12:11:02-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $9.0 (Plus price on listing: $8.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 1
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 2; buyers 1
- Vendor founded: 2026-11-23; dates {'start_date': '2026-12-02T06:32:14.178588-06:00', 'end_date': None, 'schema_end_date': '2027-12-10T11:11:01.556116-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $9.0 (Lifetime Deal): Cloudflare accounts: 1; Macs per account: Every Mac; Domains and addresses: Unlimited

### Pre-fill: overlap and gap
- AppSumo subcategory `email-inbox-management` -> capability pool `email_aliases` (capability-pools.md section 7)
- Owned tools in that pool (capabilities.csv): ProxiedMail [Med] Code-based x1 -> Plus Plan; Shroud.email [Med] Code-based x1; Mutant Mail [Low] Code-based x2; Paced Email [Low] Code-based x1 -> Single

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions make but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/3 entry-tier items are No/0. Key: Cloudflare accounts: 1; Macs per account: Every Mac; Domains and addresses: Unlimited
- Vendor health: **0** - 0 reviews; founded 2026-11
- Price/budget fit: **4** - Entry $9 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Do my domains need to be on Cloudflare?** Yes. EmailFast uses Cloudflare Email Routing to receive and Email Sending to send, and moving a domain onto Cloudflare's free plan takes a few minutes.
- **What does one code cover?** One Cloudflare account, on every Mac connected to it, with unlimited domains and addresses. Stack up to 3 codes for 3 accounts; EmailFast needs macOS 26 or later.
- **Is this really lifetime access?** Yes. You keep your licence and every future update, and AppSumo's 60 day refund window applies.
- **What does Cloudflare charge?** Receiving is free and unlimited. Sending needs Cloudflare's Workers Paid plan for your whole account, with 3,000 sends a month included, and Cloudflare bills you for it directly.
- **Are 3,000 sends a month enough?** For a personal or founder inbox, almost always: it is about 100 emails a day across all your domains, and receiving does not count.
- **Is this really self-hosting?** Yes. The mailbox, the mail and the keys live in your own Cloudflare account under your own login, and Cloudflare runs the servers, so there is nothing to patch.

### Top Q&A
- 2026-12-08 **Does the catch-all setup work for founders running .com.br domains?** Replying from the exact made-up address is the part I would use every day. Many Brazilian founders run a .com.br next to their .com, and registro.br manages DNS in its own panel. Have users connected .com.br domains through Cloudflare without trouble
  - founder: Hi, thanks for asking! Yes, a .com.br works. EmailFast only ever talks to Cloudflare, so the domain ending doesn't matter as long as the domain is in your Cloudflare account. For a .com.br that means one change at registro.br: 1. Add the domain to Cloudflare (Add a domain, the free plan is fine). Cloudflare gives you two nameservers. 2. In registro
- 2026-12-03 **Question about email system** Hi, I also find paying for multiple email accounts with Google very frustrating. I don't see many other good options beyond Exchange (not sure what its called now), especially if I want synchronized email and email that can connect to various SAS too
  - founder: Hi Sye, Thanks for asking, and I know that frustration well. It's why I built EmailFast. 1. Mobile: Not yet. EmailFast is a Mac app today. An iPhone app is next on our roadmap (emailfa.st/roadmap), reading the same mailbox in your Cloudflare account, so nothing would need setting up again. If you need your mail on your phone today, this isn't the r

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

_Next: read full Q&A with `python3 qa_fetch.py emailfast` then `python3 qa_scan.py emailfast`._
