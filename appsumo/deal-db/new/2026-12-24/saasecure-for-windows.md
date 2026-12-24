# SaaSecure for Windows  
https://appsumo.com/products/saasecure-for-windows/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-24T06:32:07-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Pro at $59.0 (Plus price on listing: $53.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 2
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-09-11; dates {'start_date': '2026-12-23T18:23:09.987202-06:00', 'end_date': None, 'schema_end_date': '2027-12-24T05:32:07.351397-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Pro** $59.0 (Lifetime Deal): for CI integration: ✗; Attestation PDF: ✗; Device bound seats: 1
- **Team** $129.0 (Lifetime Deal): for CI integration: Headless CLI; Attestation PDF: Branded Compliance; Device bound seats: 5

### Pre-fill: overlap and gap
- AppSumo subcategory `dev-utilities` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions make but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/3 entry-tier items are No/0. Key: for CI integration: ✗; Attestation PDF: ✗; Device bound seats: 1
- Vendor health: **0** - 0 reviews; founded 2026-09
- Price/budget fit: **3** - Entry $59 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Does my source code or scan data ever leave my machine?** No. SaaSecure runs entirely locally with a Rust engine. There are no uploads, no accounts, and no telemetry, so your code stays on-device the whole time.
- **Which programming languages and security flaws does SaaSecure detect?** SaaSecure supports JavaScript, TypeScript, Python, Java, PHP, Go, and Dart, and detects injection, XSS, broken crypto, SSRF, hardcoded secrets, and security misconfiguration, mapped to CWE and OWASP references.
- **How does SaaSecure avoid false positives?** Rules match on real taint sources and sink receivers instead of loose name matching, so findings point to actual vulnerabilities rather than noise.
- **How does the CLI and CI/CD integration work for teams?** The Team plan includes a headless CLI and CI/CD token so you can gate pull requests with baselines, run diff scans on changed files only, and export SARIF results into GitHub Code Scanning.
- **Can SaaSecure be used completely offline or in air-gapped environments?** Yes, SaaSecure is designed to run fully offline, making it suitable for air-gapped or regulated environments where code can't leave the network.
- **What export formats does SaaSecure support?** SaaSecure exports branded PDF reports for audits and clients, plus JSON and SARIF formats for CI pipelines and code scanning tools.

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

_Next: read full Q&A with `python3 qa_fetch.py saasecure-for-windows` then `python3 qa_scan.py saasecure-for-windows`._
