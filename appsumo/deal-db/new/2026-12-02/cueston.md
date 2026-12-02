# Cueston  
https://appsumo.com/products/cueston/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-02T04:15:12-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Launch at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2025-12-03; dates {'start_date': '2026-12-02T01:54:41.713350-06:00', 'end_date': None, 'schema_end_date': '2027-12-02T03:07:04.356359-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Launch** $49.0 (Lifetime Deal): Live guides: 25; AI answers a month: 500; Recordings a month: 1,000; Workspaces: 1; A/B tests, opt-in: No; No badge (automatic): No; SSO, SCIM, audit log: No
- **Ascent** $149.0 (Lifetime Deal): Live guides: Unlimited; AI answers a month: 2,000; Recordings a month: 5,000; Workspaces: 3; A/B tests, opt-in: Yes; No badge (automatic): Yes; SSO, SCIM, audit log: No
- **Orbit** $299.0 (Lifetime Deal): Live guides: Unlimited; AI answers a month: 10,000; Recordings a month: 20,000; Workspaces: 10; A/B tests, opt-in: Yes; No badge (automatic): Yes; SSO, SCIM, audit log: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `customer-onboarding` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/mcp/webhook but the entry-tier list does not confirm it (unverified)
- Real limits: **3** - 3/7 entry-tier items are No/0. Key: Live guides: 25; AI answers a month: 500; Recordings a month: 1,000; Workspaces: 1
- Vendor health: **0** - 0 reviews; founded 2025-12
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What is Cueston?** Cueston puts an AI agent inside your SaaS app. It answers signed-in users from your real interface and help docs, points at the right button, clicks through steps for people who get stuck, and runs your product tours, checklists and surveys.
- **Is the website sales agent included in this deal?** Yes. The self-serve sales agent (Demos in the dashboard) is in every tier. Each demo conversation uses one AI answer from your monthly allowance. The from-$299-a-month quote on our pricing page is a custom contract for higher volumes, several sites or a live demo copy of your app, and is not part of
- **What happens when I reach my monthly AI answer limit?** Every tier includes a monthly AI answer allowance (Launch 500, Ascent 2,000, Orbit 10,000), shared across your workspaces. When it runs out, the assistant and agent pause until the allowance resets at the start of next month. Extra answer packs ($10 per 1,000, on the in-app Billing page) are sold on
- **How do I set up Cueston?** Add one script tag to your app, or let the CLI or your coding agent add it. Then turn on the product agent, scan your pages with the Chrome extension and add your help docs.
- **How do I activate my deal?** Click Activate on the deal in your AppSumo account, then sign in to Cueston or create an account and click Activate on the page you land on. The plan applies to the workspace you are in. To change tiers later, upgrade or downgrade from your AppSumo account.
- **Does Cueston have an MCP server?** Yes. Cueston runs a hosted MCP server. Add it as a connector in Claude, ChatGPT, Cursor, VS Code or any MCP app and sign in; no install or key is needed.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 2 | |
| Real limits | 10 | 3 | |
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

_Next: read full Q&A with `python3 qa_fetch.py cueston` then `python3 qa_scan.py cueston`._
