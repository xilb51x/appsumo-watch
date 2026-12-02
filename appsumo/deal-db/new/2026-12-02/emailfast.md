# EmailFast  
https://appsumo.com/products/emailfast/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-02T13:11:34-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 1
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-11-23; dates {'start_date': '2026-12-02T06:32:14.178588-06:00', 'end_date': None, 'schema_end_date': '2027-12-02T12:08:00.911305-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $49.0 (Lifetime Deal): Cloudflare accounts: 1; Macs per account: Every Mac; Domains and addresses: Unlimited

### Pre-fill: overlap and gap
- AppSumo subcategory `email-inbox-management` -> capability pool `email_aliases` (capability-pools.md section 7)
- Owned tools in that pool (capabilities.csv): ProxiedMail [Med] Code-based x1 -> Plus Plan; Shroud.email [Med] Code-based x1; Mutant Mail [Low] Code-based x2; Paced Email [Low] Code-based x1 -> Single

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions make but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/3 entry-tier items are No/0. Key: Cloudflare accounts: 1; Macs per account: Every Mac; Domains and addresses: Unlimited
- Vendor health: **0** - 0 reviews; founded 2026-11
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Do my domains need to be on Cloudflare?** Yes. EmailFast uses Cloudflare Email Routing to receive and Email Sending to send, and moving a domain onto Cloudflare's free plan takes a few minutes.
- **What does one code cover?** One Cloudflare account, on every Mac connected to it, with unlimited domains and addresses. Stack up to 3 codes for 3 accounts; EmailFast needs macOS 26 or later.
- **Is this really lifetime access?** Yes. You keep your licence and every future update, and AppSumo's 60 day refund window applies.
- **What does Cloudflare charge?** Receiving is free and unlimited. Sending needs Cloudflare's Workers Paid plan for your whole account, with 3,000 sends a month included, and Cloudflare bills you for it directly.
- **Are 3,000 sends a month enough?** For a personal or founder inbox, almost always: it is about 100 emails a day across all your domains, and receiving does not count.
- **Is this really self-hosting?** Yes. The mailbox, the mail and the keys live in your own Cloudflare account under your own login, and Cloudflare runs the servers, so there is nothing to patch.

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

_Next: read full Q&A with `python3 qa_fetch.py emailfast` then `python3 qa_scan.py emailfast`._
