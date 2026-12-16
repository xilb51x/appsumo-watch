# TextFluency  
https://appsumo.com/products/textfluency/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-16T15:24:10-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: One language at $12.0 (Plus price on listing: $10.8)
- Refund window: 60 days; redeem within: 60 days; max stack: 5
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-12-01; dates {'start_date': '2026-12-16T13:00:28.207617-06:00', 'end_date': None, 'schema_end_date': '2027-12-16T14:24:09.581566-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **One language** $12.0 (Lifetime Deal): Translations included: 1; Price per translation: $12.00; Unused credits carry over: No
- **Backlist Shelf** $27.0 (Lifetime Deal): Translations included: 3; Price per translation: $9.00; Unused credits carry over: Yes
- **European Five (5 languages)** $45.0 (Lifetime Deal): Translations included: 5; Price per translation: $9.00; Unused credits carry over: No
- **Backlist Catalog** $54.0 (Lifetime Deal): Translations included: 7; Price per translation: $7.71; Unused credits carry over: Yes
- **Global Ten (10 languages)** $80.0 (Lifetime Deal): Translations included: 10; Price per translation: $8.00; Unused credits carry over: No

### Pre-fill: overlap and gap
- AppSumo subcategory `skills-learning` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **0** - No API, webhook or MCP mentioned for this deal
- Real limits: **4** - 1/3 entry-tier items are No/0. Key: Translations included: 1; Price per translation: $12.00; Unused credits carry over: No
- Vendor health: **0** - 0 reviews; founded 2026-12
- Price/budget fit: **4** - Entry $12 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Is the free sample really free?** Yes. Your first 1,000 words, no credit card needed. You just create an account so TextFluency can save it for you.
- **How long does a translation take?** Most books are ready in about 30 minutes, with all languages translated at the same time. Very long books and picture books can take a little longer, and you'll get an email when it's done.
- **My book isn't in English. Can you translate it?** Yes. Upload a book written in German, French, Spanish, Japanese or most other languages and TextFluency will translate it into English or any of its other languages, with style notes and reports returned in your book's language.
- **Which file should I upload?** Word or EPUB gives the best results. PDFs work too and get professional formatting.
- **Can I get a second opinion on my translation?** Yes, for $9.99 per language. A second AI model, separate from the one that translated it, reads the whole translation against your original line by line, and TextFluency fixes everything it catches without touching your approved names or voice.
- **How do I know what my foreign translation actually says?** Add a back-translation, which turns your finished translation back into English so you can read it the way a native reader would and spot anything that changed. It's $4.99 per language at checkout, or $6.99 later.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 0 | |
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

_Next: read full Q&A with `python3 qa_fetch.py textfluency` then `python3 qa_scan.py textfluency`._
