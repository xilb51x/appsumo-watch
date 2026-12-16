# Flowti  
https://appsumo.com/products/flowti/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-16T15:23:58-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Starter at $47.0 (Plus price on listing: $42.3)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-02-01; dates {'start_date': '2026-12-16T11:12:58.123018-06:00', 'end_date': None, 'schema_end_date': '2027-12-16T13:43:11.893999-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Starter** $47.0 (Lifetime Deal): Channel connections: 1; AI agents: 3; Active flows: 1; Monthly messages: 10k
- **Professional** $112.0 (Lifetime Deal): Channel connections: 3; AI agents: 5; Active flows: 3; Monthly messages: 30k
- **Enterprise** $364.0 (Lifetime Deal): Channel connections: 10; AI agents: 50; Active flows: 10; Monthly messages: 100k

### Pre-fill: overlap and gap
- AppSumo subcategory `ai-agents` -> capability pool `ai_chat_agents` (capability-pools.md section 21)
- Owned tools in that pool (capabilities.csv): Pickaxe [Med] License Tier 2 x1; NeuroBlock [High] Code-based x3 -> 3 Codes

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/mcp/webhook but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/4 entry-tier items are No/0. Key: Channel connections: 1; AI agents: 3; Active flows: 1; Monthly messages: 10k
- Vendor health: **0** - 0 reviews; founded 2026-02
- Price/budget fit: **3** - Entry $47 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What is Flowti?** Flowti is a platform for automating WhatsApp conversations using visual workflows, artificial intelligence agents, and integrations with business tools. It helps sales, support, and operations teams respond faster, qualify leads, and serve customers more efficiently.
- **What is Flowti used for in WhatsApp Business?** Flowti allows you to create automations for WhatsApp Business, answer frequently asked questions, capture customer data, assign conversations, send automated messages, and connect business processes with AI agents or external tools.
- **Does Flowti use the official WhatsApp Business API?** Yes. Flowti is designed to work with official WhatsApp Business channels, avoiding informal automations that could lead to account blocks or stability issues.
- **Do I need technical knowledge to use Flowti?** No. Flowti includes a visual flow editor for building no-code automations. Teams can design steps, conditions, responses, and actions without needing to rely on development for every change.
- **Can I create artificial intelligence agents to assist customers?** Yes. In Flowti, you can configure AI agents to respond to inquiries, assist with sales processes, guide users, and support customer service—all while working in tandem with automated workflows and business rules.
- **Does Flowti replace my sales or support team?** Not necessarily. Flowti helps automate repetitive tasks, respond faster, and prioritize conversations, while the human team focuses on complex cases and closing deals.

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

_Next: read full Q&A with `python3 qa_fetch.py flowti` then `python3 qa_scan.py flowti`._
