# siift  
https://appsumo.com/products/siift/

**Why in this batch:** rating None -> 1  
**Fetched:** 2026-12-10T23:34:24-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Tier 1 (Discover) at $69.0 (Plus price on listing: $62.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 4
- Rating: 1.00 from 1 reviews; distribution {'1': 1, '2': 0, '3': 0, '4': 0, '5': 0}; questions 13; buyers 17
- Vendor founded: 2025-05-12; dates {'start_date': '2026-12-09T07:50:02.379488-06:00', 'end_date': '2026-12-16T12:00:00-06:00', 'schema_end_date': None, 'timer_reason': {'reason': 'Price increase', 'messaging': {'extra_large': 'Price increases in', 'large': 'Price increases in', 'medium': 'Price increases in', 'small': 'Price increases in', 'info_tip': 'Grab this exclusive deal before the price increases!'}, 'sale_ends_at': None}, 'timer_end_date': None}; ending soon: True
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Tier 1 (Discover)** $69.0 (Lifetime Deal): Credits per month: 150
- **Tier 2 (Discover)** $129.0 (Lifetime Deal): Credits per month: 300
- **Tier 3 (Discover)** $249.0 (Lifetime Deal): Credits per month: 600
- **Tier 4 (Discover)** $449.0 (Lifetime Deal): Credits per month: 1,200

### Pre-fill: overlap and gap
- AppSumo subcategory `workflow-automation` -> capability pool `automation_glue` (capability-pools.md section 20)
- Owned tools in that pool (capabilities.csv): Activepieces [Med] License Tier 3 x1; ZeroWork [Med (High once hosted)] License Tier 3 x1; Twidget.io [Med] Business Plan (Code-based x3 -> 3 Codes)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **0** - No API, webhook or MCP mentioned for this deal
- Real limits: **5** - 0/1 entry-tier items are No/0. Key: Credits per month: 150
- Vendor health: **0** - 1 reviews, 1.00 avg; founded 2025-05
- Price/budget fit: **2** - Entry $69 vs ~$100 November discretionary (no business tool budget); refund 60 days
- Unanswered top questions: 2

### FAQ (first 6)
- **What is siift exactly?** siift is an AI-native strategy and operations platform that maps your business, scores your assumptions with evidence, and guides you on what to focus on next.
- **Who is siift for?** Entrepreneurs, business owners, founding teams, growing startups, product leaders, and innovators inside larger organizations.
- **Does siift only work for software startups?** No. siift supports software, hardware, and service-based businesses, whether they're new ventures or new initiatives inside an existing company.
- **Is siift a business plan or startup idea generator?** It can produce business plans and ideas, but it goes further by adapting to real-world feedback and execution data as a living, scalable AI-native business operating system.
- **Does siift replace consultants, accelerators or advisors?** No. siift complements human advisors, teammates, and accelerators, while also offering a basic alternative to innovators who can't easily access or afford such support.
- **What happens to my data?** siift is privacy-first: it uses encryption and zero-data-retention, doesn't sell your data, and doesn't let AI models train on your ideas or IP.

### Top Q&A
- 2026-12-11 **Is this mainly helpful for product research or even service-led businesses?** While I understand the market research use-case, it appears siift is cut-out to help product businesses better. My question is -- if we are thinking about "productizing a service" and want to do market research and GTM around it will siift be helpful
  - (no founder reply)
- 2026-12-10 **MCP followup questions** Thank you! This is exactly the use case envisaged. A few follow-up questions: 1. Is external MCP access included in all AppSumo tiers? 2. Do external MCP read/write operations consume siift credits, or only siift’s own AI processing? 3. Can external 
  - founder: Np! 1. Yes 2. Yes external do, depending on the request you can offload a lot of it to your external assistant. 3. No, the external agents can read the board, but siift-based actions are done by siift agents. 4. No, the complete schema is not available for export. You can get it to export some structured data through a well defined request. 5. If y
- 2026-12-11 **Will you consider making MCP availabe (without credit consumption) for agent use?** I am interested in siift but am concerned about the credit consumption model. Under what circumstances would you consider allowing mcp calls to be included, without additional credit consumption?
  - (no founder reply)
- 2026-12-10 **Question not entirely answered** Thank you. Your previous response confirmed MCP availability and the intended use case, which was very helpful. However, three specific questions remain: 1. Is MCP included in every AppSumo tier and the free plan? 2. Do external MCP read/write operat
  - founder: 1. Yes 2. Yes 3. To setup siift in an external agent, just copy and paste the contents of this page into your external agent: https://siift.ai/mcp-setup-prompt
- 2026-12-10 **Not sure on how credit will use.** Can you further celebrate how tier 1 work and what that credit we can do,
  - founder: Sure, the system runs on usage credits, every task takes between 1 to 20 credits, based on complexity, just like ChatGPT or Claude. You can use to brainstorm ideas, do web research, come up with plans and files, or automate work across 200+ other popular tools like social media, CRMs, Outreach systems, etc. You can also connect your external agents

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 0 | |
| Real limits | 10 | 5 | |
| Vendor health | 10 | 0 | |
| Passive fit | 15 |  | |
| Bots that would use it | 5 |  | |
| Side-hustle angle | 5 |  | |
| Price/budget fit | 10 | 2 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py siift` then `python3 qa_scan.py siift`._
