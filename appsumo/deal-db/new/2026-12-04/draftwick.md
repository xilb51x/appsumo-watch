# Draftwick  
https://appsumo.com/products/draftwick/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-04T14:50:30-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Tier 1 at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-11-14; dates {'start_date': '2026-12-04T08:41:56.042667-06:00', 'end_date': None, 'schema_end_date': '2027-12-04T13:50:29.684392-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Tier 1** $49.0 (Lifetime Deal): Books a month, own AI key: 4; Books on us, no expiry: 1; Words a book, at most: 30,000
- **Tier 2** $98.0 (Lifetime Deal): Books a month, own AI key: 8; Books on us, no expiry: 2; Words a book, at most: 30,000
- **Tier 3** $147.0 (Lifetime Deal): Books a month, own AI key: 12; Books on us, no expiry: 3; Words a book, at most: 30,000

### Pre-fill: overlap and gap
- AppSumo subcategory `books` -> capability pool `books_ebooks` (capability-pools.md section 16)
- Owned tools in that pool (capabilities.csv): First Book ai [High] License Tier 4 x1; youbooks [Med] License Tier 1 x1

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions make but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/3 entry-tier items are No/0. Key: Books a month, own AI key: 4; Books on us, no expiry: 1; Words a book, at most: 30,000
- Vendor health: **0** - 0 reviews; founded 2026-11
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **How do I start my first book?** Redeem your code at draftwick.com/redeem and sign in with the link we email you. Start a book with one sentence about it, change the outline until it is yours, approve it, and Draftwick drafts the chapters for you to edit.
- **AI lifetime deals often get cut back. Why will this one last?** Each code gives you 4 whole books a month written on your own AI key, so our cost does not grow with your use and the deal pays its own way. Each code also brings 1 whole book on our AI that never expires; a book is up to 30,000 words, and unused monthly books do not carry over.
- **What does one book include?** The whole book, up to 30,000 words, plus 2 chapters written again by the AI, 5 passage rewrites and 2 new outlines at the outline step. Your own edits are always free and never counted. When a book's AI rewrites are used up, they stop for that book; your edits and undo still work.
- **Do the books from my code expire?** No. The books on our AI from an AppSumo code never expire: they are yours until you use them. Your account page shows your AppSumo tier, your code by its last 4 characters, and how many of those books are left.
- **Do I need my own AI key?** Yes, for the monthly books: they need your own Poe or Anthropic account. Save its key on your account page, and that provider bills those AI calls to your account with it. Only Claude models are supported: a key for another AI is not accepted. If your key is refused or runs out, the book stops with 
- **What happens to my code if Draftwick is sold?** Your deal goes with Draftwick. AppSumo's Partner Terms oblige us, before any sale closes, to have the new owner agree in writing to honor every AppSumo code for the deal's full term. Your books and their files are yours: download them from your account whenever you like.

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

_Next: read full Q&A with `python3 qa_fetch.py draftwick` then `python3 qa_scan.py draftwick`._
