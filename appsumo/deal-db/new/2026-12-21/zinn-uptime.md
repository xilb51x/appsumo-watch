# Zinn® Uptime  
https://appsumo.com/products/zinn-uptime/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-21T06:32:19-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Tier 1 at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2025-04-14; dates {'start_date': '2026-12-20T05:57:08.763458-06:00', 'end_date': None, 'schema_end_date': '2027-12-21T05:32:19.315666-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Tier 1** $49.0 (Lifetime Deal): Monitored addresses: 50; Check interval: Every minute
- **Tier 2** $99.0 (Lifetime Deal): Monitored addresses: 150; Check interval: Every minute
- **Tier 3** $199.0 (Lifetime Deal): Monitored addresses: 500; Check interval: Every minute

### Pre-fill: overlap and gap
- AppSumo subcategory `dev-utilities` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/mcp/webhook but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/2 entry-tier items are No/0. Key: Monitored addresses: 50; Check interval: Every minute
- Vendor health: **0** - 0 reviews; founded 2025-04
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What do I get with this deal?** Tier 1 adds 50 web addresses, Tier 2 adds 150 and Tier 3 adds 500, on top of the 10 every Zinn account watches free, so you can watch 60, 160 or 510 in all, each one checked every minute, for one payment with no monthly fee. Every tier includes every alert channel, SSL and domain expiry warnings, he
- **How often are websites checked?** Every minute, for every address on the account.
- **How quickly will I be told a site is down?** By default a site is marked down after two failed checks in a row, each one confirmed by a second check, so on one-minute checks you hear in about two minutes.
- **How do you avoid false alarms?** Every failed check is repeated straight away by a second, independent checker on a different network. Only a failure both agree on counts, and a bot-protection challenge is never counted as down.
- **Does the site have to be hosted with Zinn Digital®?** No. Zinn® Uptime watches any public web address, wherever it is hosted, with nothing to install.
- **Which alert channels are supported?** Email to every account member, plus Slack, Telegram and signed webhooks, and text message (SMS) or WhatsApp to the phone each person verifies on their own account. Uptime texts and WhatsApp messages are not sent to US or Canadian (+1) numbers; people there get alerts by email, Slack, Telegram or web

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

_Next: read full Q&A with `python3 qa_fetch.py zinn-uptime` then `python3 qa_scan.py zinn-uptime`._
