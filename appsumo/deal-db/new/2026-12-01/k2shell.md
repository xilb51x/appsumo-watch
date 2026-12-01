# K2Shell  
https://appsumo.com/products/k2shell/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-01T07:48:20-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: License Tier 1 at $69.0 (Plus price on listing: $62.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 1
- Vendor founded: 2017-11-01; dates {'start_date': '2026-11-30T14:45:59.491550-06:00', 'end_date': None, 'schema_end_date': '2027-12-01T06:11:34.691569-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **License Tier 1** $69.0 (Lifetime Deal): Users: 1; Enrolled servers: 10; Open connections at once: 3; Backup storage: 1 GiB; AI commands per day: 5,000; Monitoring interval: 5 minutes; Recording storage: 256 MiB, 30 days
- **License Tier 2** $138.0 (Lifetime Deal): Users: 2; Enrolled servers: 30; Open connections at once: 6; Backup storage: 5 GiB; AI commands per day: 10,000; Monitoring interval: 1 minute; Recording storage: 512 MiB, 60 days
- **License Tier 3** $207.0 (Lifetime Deal): Users: 5; Enrolled servers: 75; Open connections at once: 15; Backup storage: 15 GiB; AI commands per day: 25,000; Monitoring interval: 1 minute; Recording storage: 1 GiB, 90 days

### Pre-fill: overlap and gap
- AppSumo subcategory `dev-utilities` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions mcp/webhook but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/7 entry-tier items are No/0. Key: Users: 1; Enrolled servers: 10; Open connections at once: 3; Backup storage: 1 GiB
- Vendor health: **2** - 0 reviews; founded 2017-11
- Price/budget fit: **2** - Entry $69 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Do I need my own AI subscription?** Yes, K2Shell connects to the AI client you already use, such as Claude, ChatGPT or Cursor. We do not supply or charge for AI models.
- **Which servers work?** Any Linux server you can reach over SSH works in the browser terminal and file manager. AI access, monitoring and backups need the server enrolled with a one-line command, run as root or with sudo.
- **Can K2Shell read my passwords?** No, your vault is encrypted in your browser before it is sent, and we store only the encrypted data. If you forget your master password and have no recovery code, we cannot recover the vault.
- **What if my server is behind a firewall or NAT?** Its SSH port must be reachable from K2Shell for now. There is no tunnel agent yet, so please check this before buying.
- **Is there a desktop or mobile app?** No, K2Shell is a web app that runs in any modern browser, including on phones.
- **Can I add more servers later?** Stack up to 3 codes during the deal, or move to a monthly or yearly Pro or Team plan at any time.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 2 | |
| Real limits | 10 | 5 | |
| Vendor health | 10 | 2 | |
| Passive fit | 15 |  | |
| Bots that would use it | 5 |  | |
| Side-hustle angle | 5 |  | |
| Price/budget fit | 10 | 2 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py k2shell` then `python3 qa_scan.py k2shell`._
