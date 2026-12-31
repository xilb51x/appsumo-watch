# Bridgistic MCP  
https://appsumo.com/products/bridgistic-mcp/

**Why in this batch:** RADAR (labs); rating None -> 5  
**Fetched:** 2026-12-31T06:31:34-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Solo at $45.0 (Plus price on listing: $40.5)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: 5.00 from 1 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 1}; questions 0; buyers 1
- Vendor founded: 2026-08-17; dates {'start_date': '2026-12-16T05:55:52.106070-06:00', 'end_date': None, 'schema_end_date': '2027-12-31T04:53:16.140050-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Solo** $45.0 (Lifetime Deal): Sites: 1; MCP requests per month: 5,000; Manual snapshots: 50; WordPress connector: Optional
- **Studio** $135.0 (Lifetime Deal): Sites: 3; MCP requests per month: 10,000; Manual snapshots: 100; WordPress connector: Optional
- **Agency** $275.0 (Lifetime Deal): Sites: 10; MCP requests per month: Unlimited; Manual snapshots: 200; WordPress connector: Optional

### Pre-fill: overlap and gap
- AppSumo subcategory `apis-integrations` -> capability pool `automation_glue` (capability-pools.md section 20)
- Owned tools in that pool (capabilities.csv): Activepieces [Med] License Tier 3 x1; ZeroWork [Med (High once hosted)] License Tier 3 x1; Twidget.io [Med] Business Plan (Code-based x3 -> 3 Codes); Toone [unrated] Toone Pro lifetime; AnyOAuth [unrated] Agency lifetime (3 codes); ClickRuntime [unrated] License Tier 1 x2 (1 activated, 1 left unactivated)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **5** - Entry tier lists: MCP requests per month: 5,000
- Real limits: **5** - 0/4 entry-tier items are No/0. Key: Sites: 1; MCP requests per month: 5,000; Manual snapshots: 50; WordPress connector: Optional
- Vendor health: **0** - 1 reviews, 5.00 avg; founded 2026-08
- Price/budget fit: **3** - Entry $45 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Do I need WordPress?** No. The hosted MCP connection can read saved homepage evidence from verified websites. The plugin adds WordPress-specific tools.
- **Can I edit a non-WordPress CMS?** The cloud tools read saved website evidence. Changes to other CMSs require a separately supported connector.
- **How does AppSumo activation work?** Choose Activate in AppSumo to open the Bridgistic dashboard. If asked, sign in or create an account with your email and verify it. Your purchased tier is applied automatically.
- **Which MCP clients can I use?** Use a client that supports Streamable HTTP and a bearer token. The License page provides the endpoint and lets you create a revocable connection key.
- **What counts as an AI request?** A cloud tool call or signed WordPress bridge request consumes one request from the license’s monthly allowance. Your AI provider is billed separately.
- **Are Studio requests shared across my sites?** Yes. One Studio license includes 10,000 requests across its sites each UTC calendar month.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 5 | |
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

_Next: read full Q&A with `python3 qa_fetch.py bridgistic-mcp` then `python3 qa_scan.py bridgistic-mcp`._
