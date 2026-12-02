# Call402 Credit Packs  
https://appsumo.com/products/call402-credit-packs/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-02T06:31:20-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Starter at $19.0 (Plus price on listing: $17.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 4
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-09-20; dates {'start_date': '2026-12-02T05:16:01.628195-06:00', 'end_date': None, 'schema_end_date': '2027-12-02T05:19:52.740440-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Starter** $19.0 (Lifetime Deal): Prepaid credit: $25; Debits only on success: Yes
- **Builder** $49.0 (Lifetime Deal): Prepaid credit: $75; Debits only on success: No
- **Pro** $99.0 (Lifetime Deal): Prepaid credit: $175; Debits only on success: No
- **Agency** $249.0 (Lifetime Deal): Prepaid credit: $500; Debits only on success: No

### Pre-fill: overlap and gap
- AppSumo subcategory `apis-integrations` -> capability pool `automation_glue` (capability-pools.md section 20)
- Owned tools in that pool (capabilities.csv): Activepieces [Med] License Tier 3 x1; ZeroWork [Med (High once hosted)] License Tier 3 x1; Twidget.io [Med] Business Plan (Code-based x3 -> 3 Codes)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/mcp but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/2 entry-tier items are No/0. Key: Prepaid credit: $25
- Vendor health: **0** - 0 reviews; founded 2026-09
- Price/budget fit: **4** - Entry $19 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Do I need an account or API key?** No account or subscription is required. You can pay per call with x402, or use an optional prepaid key: it's free to get, you top it up with USDC, and each successful call draws from the balance. Prepaid balances never expire and are non-refundable.
- **Can I pay by card?** Yes. You can buy a prepaid credit pack by card on the pricing page, from Starter at $19 for $25 of credit up to Agency at $249 for $500 of credit. You get a single-use code to redeem on your prepaid key. New keys can also claim $5 of free credit with no card needed.
- **How does payment work?** Your agent calls an endpoint and gets an HTTP 402 Payment Required response with the price. It pays in USDC via the x402 protocol, and the data returns with a signed receipt.
- **What tools are available, and what do they cost?** There are 32 tools in total, each with its own per-call price and REST endpoint, listed on the full tools page. Prepaid credit spends on 28 of the 32 tools; PDF to Markdown, Company Jobs, WCAG Quick Check and PDF OCR are pay-per-call only.
- **Can I use REST or MCP?** Both are supported. REST endpoints include /v1/company-profile, /v1/hiring-summary, /v1/jobs, /v1/seo-audit, /v1/patents, and more. The MCP endpoint is https://api.call402.dev/mcp and accepts POST JSON-RPC 2.0.
- **How do signed receipts work?** Every paid call returns an Ed25519-signed receipt. Verification is public: fetch the public key or POST a receipt to https://api.call402.dev/v1/receipts/verify.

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
| Price/budget fit | 10 | 4 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py call402-credit-packs` then `python3 qa_scan.py call402-credit-packs`._
