# Viktor  
https://appsumo.com/products/viktor/

**Why in this batch:** end date None -> 2027-01-01T05:59:59Z; now ENDING SOON  
**Fetched:** 2026-12-22T06:32:19-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $0.0 (Plus price on listing: $0.0)
- Refund window: 0 days; redeem within: None days; max stack: 1
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 1778
- Vendor founded: 2023-08-28; dates {'start_date': '2026-11-07T08:46:35-06:00', 'end_date': '2026-12-31T23:59:59-06:00', 'schema_end_date': None, 'timer_reason': {'reason': 'General access ending', 'messaging': {'extra_large': 'Deal ends in', 'large': 'Deal ends in', 'medium': 'Deal ends in', 'small': 'Deal ends in', 'info_tip': "This deal is only in our store for a limited time. Don't miss out!"}, 'sale_ends_at': None}, 'timer_end_date': None}; ending soon: True
- Plan types: [['Freebie', None, None]]; time-limited plans: ['1 Code']

### Tiers
- **1 Code** $0.0 (Freebie): when you sign up, in place of the standard free credits: $100 in free credits; your first invoice: Up to $200 off; to Sumo-lings: Exclusive

### Pre-fill: overlap and gap
- AppSumo subcategory `ai-agents` -> capability pool `ai_chat_agents` (capability-pools.md section 21)
- Owned tools in that pool (capabilities.csv): Pickaxe [Med] License Tier 2 x1; NeuroBlock [High] Code-based x3 -> 3 Codes

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/mcp/zapier/make but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/3 entry-tier items are No/0. Key: when you sign up, in place of the standard free credits: $100 in free credits; your first invoice: Up to $200 off; to Sumo-lings: Exclusive
- Vendor health: **1** - 0 reviews; founded 2023-08
- Price/budget fit: **5** - Entry $0 vs ~$100 November discretionary (no business tool budget); refund 0 days

### FAQ (first 6)
- **What is Viktor, exactly?** Viktor is an AI employee that lives in Slack and Microsoft Teams. He has his own computer in the cloud where he writes and runs code to complete tasks. He's an AI employee who does real work.
- **How is Viktor different from ChatGPT?** He’s an AI employee who does real work.
- **What tools does Viktor connect to?** Viktor connects to 9,800+ tools through managed connectors, plus 27 native integrations, covering CRM, finance, marketing, dev tools, and more. If a tool isn't listed, Viktor can often build a custom integration.
- **Is my data secure?** Yes. Each user gets an isolated compute environment, data is encrypted in transit and at rest, Viktor only accesses tools you explicitly connect, and Viktor never trains on your data. Viktor is SOC 2 Type 1 compliant.
- **Does Viktor have access to all my messages?** No. Viktor only sees the channels and chats he's invited to. You control where he can read and respond, and you can remove him from any channel at any time.
- **Can Viktor make mistakes?** Yes. Viktor is capable, not infallible. He double-checks his work and asks for confirmation before high-stakes actions like sending emails or deploying to production.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 2 | |
| Real limits | 10 | 5 | |
| Vendor health | 10 | 1 | |
| Passive fit | 15 |  | |
| Bots that would use it | 5 |  | |
| Side-hustle angle | 5 |  | |
| Price/budget fit | 10 | 5 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py viktor` then `python3 qa_scan.py viktor`._
