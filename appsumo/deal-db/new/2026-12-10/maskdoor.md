# MaskDoor  
https://appsumo.com/products/maskdoor/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-10T12:11:39-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2027-11-01; dates {'start_date': '2026-12-10T08:03:13.327038-06:00', 'end_date': None, 'schema_end_date': '2027-12-10T11:11:39.110983-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $49.0 (Lifetime Deal): Seats: 1; Document & OCR pages/mo: 2000; Custom regex rules: Unlimited; MCP gateways: 2; Team DLP policies: No; White-label CNAME: No
- **2 Codes** $98.0 (Lifetime Deal): Seats: 5; Document & OCR pages/mo: 15000; Custom regex rules: Unlimited; MCP gateways: 10; Team DLP policies: Yes; White-label CNAME: No
- **3 Codes** $147.0 (Lifetime Deal): Seats: 15; Document & OCR pages/mo: 60000; Custom regex rules: Unlimited; MCP gateways: 50; Team DLP policies: Yes; White-label CNAME: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `vpn-privacy` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **5** - Entry tier lists: MCP gateways: 2
- Real limits: **5** - 2/6 entry-tier items are No/0. Key: Seats: 1; Document & OCR pages/mo: 2000; Custom regex rules: Unlimited; MCP gateways: 2
- Vendor health: **0** - 0 reviews; founded 2027-11
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Does tokenizing data degrade the LLM's reasoning quality?** No. MaskDoor uses semantic, type-preserving tokens such as [PERSON_1], [COMPANY_1], and [IBAN_1] rather than generic [REDACTED] blocks. The model keeps entity relationships, reasons across steps, and passes the same tokens back for re-hydration.
- **What happens to my data if a server restarts or the TTL expires?** Token dictionaries live in volatile RAM. When a session expires or the process restarts, that dictionary is gone. The original records stay in your CRM or database.
- **How fast is the Reverse Proxy MCP Gateway?** Text and JSON-RPC tokenization adds under 15ms. That is small next to typical model inference, which usually takes hundreds of milliseconds to a few seconds.
- **Can I sign a GDPR Data Processing Agreement with MaskDoor?** Yes. Paid plans, including Agency white-label workspaces, include a standard EU GDPR Article 28 DPA. The current text is published at maskdoor.com/dpa.
- **Does n8n Cloud become compliant if I add MaskDoor?** No. n8n Cloud's own logs and region are still your review. MaskDoor stops the model from receiving raw identifiers.
- **Helpful links** - Help Center - Albert Crespillo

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

_Next: read full Q&A with `python3 qa_fetch.py maskdoor` then `python3 qa_scan.py maskdoor`._
