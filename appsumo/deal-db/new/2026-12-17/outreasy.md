# Outreasy  
https://appsumo.com/products/outreasy/

**Why in this batch:** RADAR (labs); price $49.0 -> $250.0; Plus price $44.1 -> $225.0; tiers [['Starter', 49.0]] -> [['Starter', 250.0]]  
**Fetched:** 2026-12-17T06:31:45-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Starter at $250.0 (Plus price on listing: $225.0)
- Refund window: 60 days; redeem within: 60 days; max stack: 1
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2024-01-01; dates {'start_date': '2026-12-16T02:18:57.598719-06:00', 'end_date': None, 'schema_end_date': '2027-12-17T05:31:45.349417-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Starter** $250.0 (Lifetime Deal): Business workspace: 1; AI chat & voice: Usage limits apply; Tasks & meetings: Yes; Google Calendar sync: Yes; CRM & leads: Basic; Email & social tools: Yes; Approval controls: Yes; Support: Community

### Pre-fill: overlap and gap
- AppSumo subcategory `crm` -> capability pool `lead_data` (capability-pools.md section 8)
- Owned tools in that pool (capabilities.csv): Influencify [Low] License Tier 1 x1; LeadRocks [Low] Code-based x1 -> 1 Code

### Auto-scores (0-5)
- API/webhook/MCP in tier: **0** - No API, webhook or MCP mentioned for this deal
- Real limits: **5** - 0/8 entry-tier items are No/0. Key: Business workspace: 1; AI chat & voice: Usage limits apply; CRM & leads: Basic; Support: Community
- Vendor health: **1** - 0 reviews; founded 2024-01
- Price/budget fit: **0** - Entry $250 vs ~$100 November discretionary (no business tool budget); refund 60 days — over budget

### FAQ (first 6)
- **What is Outreasy?** Outreasy is an AI executive assistant that works across chat, voice notes, and live voice to handle tasks, calendar, leads, CRM, outreach, social publishing, email, and browser-based work for your business.
- **How do I talk to the assistant?** You can type in chat, send a voice note, or hold a live, real-time voice conversation with Outreasy.
- **What is the Knowledge Center?** It's where you teach Outreasy your offers, prices, documents, and way of working. That memory powers every answer and action the assistant takes.
- **How does social publishing work?** You connect your own social accounts and Outreasy drafts, schedules, and publishes posts in your business voice, from inside the workspace.
- **How do the browser agent and Chrome extension work?** Pair the Chrome extension and ask Outreasy to work inside your own browser: researching companies, finding contacts, or filling forms step by step. It only acts on sites you allow, shows a stop control, and logs every step.
- **Will the AI do things without my permission?** Auto Mode runs routine work automatically, but anything involving money always pauses for your approval first.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 0 | |
| Real limits | 10 | 5 | |
| Vendor health | 10 | 1 | |
| Passive fit | 15 |  | |
| Bots that would use it | 5 |  | |
| Side-hustle angle | 5 |  | |
| Price/budget fit | 10 | 0 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py outreasy` then `python3 qa_scan.py outreasy`._
