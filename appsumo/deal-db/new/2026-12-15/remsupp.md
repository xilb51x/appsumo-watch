# RemSupp  
https://appsumo.com/products/remsupp/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-15T03:50:53-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2021-06-21; dates {'start_date': '2026-12-14T10:06:52.394472-06:00', 'end_date': None, 'schema_end_date': '2027-12-15T02:50:43.670136-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $49.0 (Lifetime Deal): Managed devices: 3; User: 1
- **2 Codes** $98.0 (Lifetime Deal): Managed devices: 10; User: 1
- **3 Codes** $147.0 (Lifetime Deal): Managed devices: 25; User: 1

### Pre-fill: overlap and gap
- AppSumo subcategory `remote-collaboration` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **0** - No API, webhook or MCP mentioned for this deal
- Real limits: **5** - 0/2 entry-tier items are No/0. Key: Managed devices: 3; User: 1
- Vendor health: **2** - 0 reviews; founded 2021-06
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What is remote desktop software and how does it work?** Remote desktop software lets you connect to and control another computer over the internet. It transmits screen data and input commands in real time, so you can interact with the device as if you were sitting in front of it.
- **Is RemSupp secure?** Yes. RemSupp uses encryption, authentication, and a P2P-first connection architecture to keep sessions secure and fast, with TLS 1.2 and end-to-end encryption protecting every connection.
- **Who should use remote desktop software?** IT teams, businesses, remote workers, and service providers use remote desktop tools to manage systems, provide support, and enable flexible work environments.
- **Can I access computers without someone being present?** Yes. RemSupp supports unattended remote access, allowing you to connect to configured devices without someone having to accept each session.
- **Can I transfer files between computers?** Yes. RemSupp supports file and folder transfers, clipboard synchronization and remote screenshots.
- **Does RemSupp support multiple technicians?** es. RemSupp PRO supports team user management and permission levels. The exact number of users depends on the AppSumo license tier.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 0 | |
| Real limits | 10 | 5 | |
| Vendor health | 10 | 2 | |
| Passive fit | 15 |  | |
| Bots that would use it | 5 |  | |
| Side-hustle angle | 5 |  | |
| Price/budget fit | 10 | 3 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py remsupp` then `python3 qa_scan.py remsupp`._
