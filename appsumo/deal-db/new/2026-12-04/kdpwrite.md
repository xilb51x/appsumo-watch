# kdpwrite  
https://appsumo.com/products/kdpwrite/

**Why in this batch:** RADAR (labs); price $39.0 -> $15.0; Plus price $35.1 -> $13.5; tiers [['Starter', 39.0], ['Author', 78.0], ['Studio', 117.0]] -> [['1 Code', 15.0], ['2 Codes', 30.0], ['3 Codes', 45.0]]  
**Fetched:** 2026-12-04T06:31:30-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $15.0 (Plus price on listing: $13.5)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-08-28; dates {'start_date': '2026-11-29T23:14:49.237558-06:00', 'end_date': None, 'schema_end_date': '2027-12-04T05:03:54.763616-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $15.0 (Lifetime Deal): Books per month: 3; Chapters per book: Up to 12; Audio narration: No; All 7 languages: No; Priority support: No
- **2 Codes** $30.0 (Lifetime Deal): Books per month: 10; Chapters per book: Up to 25; Audio narration: Yes; All 7 languages: No; Priority support: No
- **3 Codes** $45.0 (Lifetime Deal): Books per month: 30; Chapters per book: Up to 40; Audio narration: Yes; All 7 languages: Yes; Priority support: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `books` -> capability pool `books_ebooks` (capability-pools.md section 16)
- Owned tools in that pool (capabilities.csv): First Book ai [High] License Tier 4 x1; youbooks [Med] License Tier 1 x1

### Auto-scores (0-5)
- API/webhook/MCP in tier: **0** - No API, webhook or MCP mentioned for this deal
- Real limits: **3** - 3/5 entry-tier items are No/0. Key: Books per month: 3; Chapters per book: Up to 12; Audio narration: No; All 7 languages: No
- Vendor health: **0** - 0 reviews; founded 2026-08
- Price/budget fit: **4** - Entry $15 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Can I publish these books on KDP?** You can upload the files kdpwrite exports, but you are responsible for the final book. Review and edit it, and follow the platform's content guidelines.
- **Do I have to disclose AI?** Yes. Amazon asks publishers to disclose AI-generated content when submitting a title. kdpwrite does not hide that, and neither should you.
- **Which formats do I get?** EPUB for ebooks and a 6x9in print layout you can save as PDF for paperbacks. A paperback cover still needs the platform cover template.
- **Can I use my own language?** Yes. Pick from English, Spanish, French, German, Italian, Portuguese or Arabic.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 0 | |
| Real limits | 10 | 3 | |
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

_Next: read full Q&A with `python3 qa_fetch.py kdpwrite` then `python3 qa_scan.py kdpwrite`._
