# schemagate  
https://appsumo.com/products/schemagate/

**Why in this batch:** RADAR (labs); rating None -> 5  
**Fetched:** 2026-12-06T06:31:31-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Starter at $5.0 (Plus price on listing: $4.5)
- Refund window: 60 days; redeem within: 60 days; max stack: 4
- Rating: 5.00 from 1 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 1}; questions 0; buyers 4
- Vendor founded: 2026-09-06; dates {'start_date': '2026-11-23T11:11:22.465575-06:00', 'end_date': None, 'schema_end_date': '2027-12-06T05:31:31.215628-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Starter** $5.0 (Lifetime Deal): Team members: 1; Database connections: 1; AI questions per month: 30; Spreadsheet storage: 10 MB; Per-person access rules: No; Claude/ChatGPT connector: No
- **Team** $59.0 (Lifetime Deal): Team members: 3; Database connections: 2; AI questions per month: 200; Spreadsheet storage: 50 MB; Per-person access rules: Yes; Claude/ChatGPT connector: No
- **Business** $119.0 (Lifetime Deal): Team members: 10; Database connections: 5; AI questions per month: 600; Spreadsheet storage: 200 MB; Per-person access rules: Yes; Claude/ChatGPT connector: No
- **Agency** $199.0 (Lifetime Deal): Team members: Unlimited; Database connections: 10; AI questions per month: 1,500; Spreadsheet storage: 500 MB; Per-person access rules: Yes; Claude/ChatGPT connector: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `data-reporting` -> capability pool `reporting_data` (capability-pools.md section 21)
- Owned tools in that pool (capabilities.csv): Two Minute Reports [Med] License Tier 3 x1

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions mcp but the entry-tier list does not confirm it (unverified)
- Real limits: **4** - 2/6 entry-tier items are No/0. Key: Team members: 1; Database connections: 1; AI questions per month: 30; Spreadsheet storage: 10 MB
- Vendor health: **0** - 1 reviews, 5.00 avg; founded 2026-09
- Price/budget fit: **4** - Entry $5 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Do I need a database?** No. Upload CSV or Excel files, or start with the sample company data.
- **Can it change my data?** No. Every query is checked to be a single read-only SELECT before it runs, and on PostgreSQL, MySQL and uploaded files the database session itself is read-only. We still recommend connecting with a read-only database login.
- **Is my data sent to the AI?** The AI sees your question, table and column names, and a few short category codes such as 'EUR' or 'cancelled' so it spells filters correctly (an admin can turn this off per database). Database rows are not sent to our AI. On the Agency plan, if you use the Claude or ChatGPT connector, query results
- **What happens when my monthly questions run out?** Add your own OpenAI, Anthropic or Gemini key for unlimited questions, or wait for next month. Dashboards keep refreshing either way.
- **Which databases does it support?** PostgreSQL, MySQL/MariaDB, SQL Server and Oracle reachable from the internet, plus CSV and Excel uploads.
- **How do access rules work?** Give a table a role (for example payroll) and give teammates roles. Owners and admins see everything; members only see tables their roles allow.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 2 | |
| Real limits | 10 | 4 | |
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

_Next: read full Q&A with `python3 qa_fetch.py schemagate` then `python3 qa_scan.py schemagate`._
