# RemSupp Remote Desktop  
https://appsumo.com/products/remsupp/

**Why in this batch:** RADAR (labs); price $49.0 -> $59.0; Plus price $44.1 -> $53.1; tiers [['1 Code', 49.0], ['2 Codes', 98.0], ['3 Codes', 147.0]] -> [['1 Code', 59.0], ['2 Codes', 118.0], ['3 Codes', 177.0]]  
**Fetched:** 2026-12-29T06:32:24-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $59.0 (Plus price on listing: $53.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 5; buyers 30
- Vendor founded: 2021-06-21; dates {'start_date': '2026-12-14T10:06:52.394472-06:00', 'end_date': None, 'schema_end_date': '2027-12-29T05:32:24.136035-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $59.0 (Lifetime Deal): Managed devices: 3; User: 1
- **2 Codes** $118.0 (Lifetime Deal): Managed devices: 10; User: 1
- **3 Codes** $177.0 (Lifetime Deal): Managed devices: 25; User: 1

### Pre-fill: overlap and gap
- AppSumo subcategory `remote-collaboration` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **0** - No API, webhook or MCP mentioned for this deal
- Real limits: **5** - 0/2 entry-tier items are No/0. Key: Managed devices: 3; User: 1
- Vendor health: **2** - 0 reviews; founded 2021-06
- Price/budget fit: **3** - Entry $59 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What is remote desktop software and how does it work?** Remote desktop software lets you connect to and control another computer over the internet. It transmits screen data and input commands in real time, so you can interact with the device as if you were sitting in front of it.
- **Is RemSupp secure?** Yes. RemSupp uses encryption, authentication, and a P2P-first connection architecture to keep sessions secure and fast, with TLS 1.2 and end-to-end encryption protecting every connection.
- **Who should use remote desktop software?** IT teams, businesses, remote workers, and service providers use remote desktop tools to manage systems, provide support, and enable flexible work environments.
- **Can I access computers without someone being present?** Yes. RemSupp supports unattended remote access, allowing you to connect to configured devices without someone having to accept each session.
- **Can I transfer files between computers?** Yes. RemSupp supports file and folder transfers, clipboard synchronization and remote screenshots.
- **Does RemSupp support multiple technicians?** es. RemSupp PRO supports team user management and permission levels. The exact number of users depends on the AppSumo license tier.

### Top Q&A
- 2026-12-26 **Team accounts / more permanent connections** My two main concerns are the limited number of permanent connections and the single-user limitation. Are there any plans to introduce team functionality in the future, allowing multiple users to have access to specific machines with customizable perm
  - founder: All of that is already available in RemSupp! While the AppSumo deal covers single-user use, upgrading to our PRO plan unlocks: Team access (up to 10 users) and permanent connections up to 200 managed devices. You can compare the full plan details anytime on our pricing page (https://remsupp.com/pricing)
- 2026-12-24 **Does it work both ways?** 
  - founder: Any device running RemSupp can both connect to other computers and receive connections, and file/clipboard transfers work both ways. Just to be 100% sure I'm answering what you need, could you tell me a little more about the specific setup or feature you're thinking of?
- 2026-12-23 **Can I remotely access mobile devices too?** 
  - founder: No, RemSupp does not support remote access to mobile devices, and we have no plans to add it. Because mobile platforms carry high security and privacy risks for remote control, we are focusing strictly on safe, reliable remote access for desktop environments (Windows, macOS, and Linux).
- 2026-12-20 **Would you explain the meaning of "One-time sessions"?** 
  - founder: One-time sessions are on-demand support connections that require user approval and revoke access the moment you disconnect - unlike permanent (unattended) access, which keeps a device linked to your account for anytime access.
- 2026-12-19 **White Labeling** Hi RemSupp team, I run a design and marketing agency and would like to use RemSupp to support my clients. Before I buy the AppSumo deal, I have a few questions about white labeling: Can I replace the RemSupp logo and name with my own branding in the 
  - founder: Hi Torben, Thanks for your questions! Here is how white labeling currently works in RemSupp: 1. Custom Logo & Name: Yes, you can upload your own logo and set your company name. These will be displayed on your RemSupp support link page as well as inside the active remote session window. 2. Custom Domain: Custom domains (like support.mydomain.com) ar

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
