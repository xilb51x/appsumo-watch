# Quotenvio  
https://appsumo.com/products/quotenvio/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-01T07:48:26-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 1
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 1; buyers 0
- Vendor founded: 2026-07-20; dates {'start_date': '2026-11-30T15:52:38.250459-06:00', 'end_date': None, 'schema_end_date': '2027-12-01T06:32:54.232327-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $49.0 (Lifetime Deal): Owner accounts: 1; Calculators: 30; Fields per calculator: 30; Rules per calculator: 60; Scenarios per calculator: 50; Retained versions: Latest 10 per calculator; Saved estimates: 1,000 total; Stored product data: 50 MiB total; Estimates/calculator/hour: 30; Estimates/IP/hour: 20; Currencies: EUR and USD; Languages: English and Spanish; Receipt downloads: PDF / HTML / JSON; Public page and iframe: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `form-builders` -> capability pool `forms_surveys` (capability-pools.md section 13)
- Owned tools in that pool (capabilities.csv): MetaSurvey [Med] Code-based x3 -> Plan 2

### Auto-scores (0-5)
- API/webhook/MCP in tier: **1** - Entry tier says: Required paid AI API: None
- Real limits: **5** - 0/17 entry-tier items are No/0. Key: Owner accounts: 1; Calculators: 30; Fields per calculator: 30; Rules per calculator: 60
- Vendor health: **0** - 0 reviews; founded 2026-07
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Can customers calculate an estimate without an account?** Yes. A published calculator works for visitors without registration or contact details; saving a receipt is subject to the public rate limits.
- **Can a visitor change the authoritative total?** No. The server validates inputs and recalculates a saved estimate against the published version.
- **Will changing my prices alter old estimates?** No. Saved receipts retain their original inputs and rules, and can reproduce the original amount. Draft changes require fresh tests and an explicit publication.
- **What does Studio include?** One owner, 30 calculators, up to 30 fields and 60 rules each, 50 scenarios and 10 retained versions each, 1,000 saved estimates and 50 MiB of total stored data. Saved receipts are limited to 30/calculator/hour and 20/IP/hour.
- **Does this send emails, take payments or sign contracts?** No. Quotenvio provides service-estimate calculators and receipts; it is not an invoicing, payment, signature or automated email service.
- **How private are saved receipt links?** Anyone with a receipt’s long random link can view it until the owner deletes it. Owner notes and scenarios are excluded from the public calculator.

### Top Q&A
- 2026-12-01 **Could you add MX Mexico (pesos) currency?** Another question: who makes the estimate? The owner or the client? Quoteenvio has reports to see estimates sold by client, over time? Products sold and so on? Thanks
  - founder: ¡Hola! Muchas gracias por tus preguntas y sugerencias. **1. Moneda mexicana (MXN)** Sí, podemos incorporar el peso mexicano sin problema. Actualmente admitimos EUR y USD, y tenemos previsto añadir MXN la próxima semana para que puedas configurar tus precios y generar presupuestos en esa moneda. **2. ¿Quién prepara el presupuesto: el propietario o e

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 1 | |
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

_Next: read full Q&A with `python3 qa_fetch.py quotenvio` then `python3 qa_scan.py quotenvio`._
