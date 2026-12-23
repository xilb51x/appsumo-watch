# CrewOra  
https://appsumo.com/products/crewora/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-23T06:31:49-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $59.0 (Plus price on listing: $53.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 5
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 1; buyers 0
- Vendor founded: 2017-12-04; dates {'start_date': '2026-12-22T12:58:32.761908-06:00', 'end_date': None, 'schema_end_date': '2027-12-23T05:31:49.043085-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $59.0 (Lifetime Deal): SI Agents: 3; Credits/month: 500; Publishing/live calls: No; Log retention: N/A; Role-based access: No; Audit-log export: No
- **2 Codes** $118.0 (Lifetime Deal): SI Agents: 10; Credits/month: 1,000; Publishing/live calls: Yes; Log retention: Standard; Role-based access: No; Audit-log export: No
- **3 Codes** $177.0 (Lifetime Deal): SI Agents: 10; Credits/month: 1,500; Publishing/live calls: Yes; Log retention: 12-month; Role-based access: No; Audit-log export: No
- **4 Codes** $236.0 (Lifetime Deal): SI Agents: 10; Credits/month: 2,000; Publishing/live calls: Yes; Log retention: Custom; Role-based access: No; Audit-log export: No
- **5 Codes** $295.0 (Lifetime Deal): SI Agents: 30; Credits/month: 2,500; Publishing/live calls: Yes; Log retention: Custom; Role-based access: Yes; Audit-log export: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `ai-agents` -> capability pool `ai_chat_agents` (capability-pools.md section 21)
- Owned tools in that pool (capabilities.csv): Pickaxe [Med] License Tier 2 x1; NeuroBlock [High] Code-based x3 -> 3 Codes

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/webhook/zapier/make but the entry-tier list does not confirm it (unverified)
- Real limits: **3** - 3/6 entry-tier items are No/0. Key: SI Agents: 3; Credits/month: 500; Publishing/live calls: No; Log retention: N/A
- Vendor health: **2** - 0 reviews; founded 2017-12
- Price/budget fit: **3** - Entry $59 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What is an SI Agent?** SI stands for Super Intelligence, the new U.S. federal term for AI set by Executive Order 14434. An SI Agent in CrewOra is an AI employee under that name: same underlying AI technology, working in a pack with its own budget and approval queue. It's not a claim of superhuman ability, and no SI Agent 
- **Can an SI Agent act without my approval?** Not for anything external. Drafts and research happen autonomously, but publishing, sending, calling, booking, and spending are default-deny and need a named human approval, logged to an exportable audit log. At the monthly credit cap, the next job is refused and logged.
- **Is the trading pack financial advice? Can it place real trades?** No. It's a research and paper-trading simulator for education only, with no real money, no brokerage connection, and no order-routing code. Results are always labeled simulated.
- **Will the call centre make cold calls for me?** No. Outbound calling doesn't run yet since there's no dialler. When it opens, it will only call from an uploaded, attested-consent list, scrubbed against do-not-call lists and limited to local calling windows.
- **What happens to my data? Can I leave?** Your approvals, audit log, and credit ledger export in one click as CSV, PDF, or JSON, and your knowledge base exports with your full workspace record. Customer data is never used to train models without explicit consent.
- **How do I start?** CrewOra is live. Create an account, pick a plan, and hire your first SI Agent the same day. Workspaces onboard pack by pack with a baseline measured first.

### Top Q&A
- 2026-12-23 **Difference between Rerun - AI Coworkers and CrewOra** What are the major differences between Rerun and CrewOra apps?
  - founder: Hi RHK — fair question, and thanks for asking it here. The two products take a different approach to the same idea: 1. Whether the AI itself is included. With Rerun, you bring your own ChatGPT or Claude subscription (or an API key) and your coworkers run on it — so on top of Rerun's price, whatever your AI plan or API meter charges is yours, and it

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 2 | |
| Real limits | 10 | 3 | |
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

_Next: read full Q&A with `python3 qa_fetch.py crewora` then `python3 qa_scan.py crewora`._
