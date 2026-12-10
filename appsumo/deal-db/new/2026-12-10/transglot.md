# Transglot  
https://appsumo.com/products/transglot/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-10T12:12:46-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Solo at $99.0 (Plus price on listing: $89.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2024-02-25; dates {'start_date': '2026-12-08T15:47:51.717707-06:00', 'end_date': None, 'schema_end_date': '2027-12-10T11:12:46.456352-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Solo** $99.0 (Lifetime Deal): AI words (total): 100,000; Projects: 3; Team seats: 3; Target languages/project: 10
- **Studio** $199.0 (Lifetime Deal): AI words (total): 300,000; Projects: 10; Team seats: 10; Target languages/project: 25
- **Agency** $399.0 (Lifetime Deal): AI words (total): 1,000,000; Projects: 25; Team seats: 25; Target languages/project: 50

### Pre-fill: overlap and gap
- AppSumo subcategory `dev-utilities` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/mcp/webhook/make but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/4 entry-tier items are No/0. Key: AI words (total): 100,000; Projects: 3; Team seats: 3; Target languages/project: 10
- Vendor health: **1** - 0 reviews; founded 2024-02
- Price/budget fit: **2** - Entry $99 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What does the lifetime deal include?** Pay once for one billing account, with projects, seats, and AI words shared across its workspaces. Solo ($99): 100,000 AI words, 3 projects, 3 seats, and 10 target languages per project. Studio ($199): 300,000 words, 10 projects, 10 seats, and 25 target languages per project. Agency ($399): 1,000,00
- **How does automatic translation work?** Connect a supported integration or push your source files, choose target languages, and enable automatic translation. New or changed strings are translated and checked automatically, with sync where the connector supports write-back. You can review and edit drafts at any time.
- **Which tools, formats, and locales are supported?** All available connectors are included, alongside API, CLI, GitHub Action, and MCP access. Work with 20 file formats and choose from 600+ locales, including regional and script variants. Each project supports 10, 25, or 50 target languages depending on your tier.
- **What do the automatic checks cover?** Included Flux translation checks placeholders, plural forms, glossary terms, and text length, with one corrective retry for blocking errors. Separate AI QA/MQM runs, Glossa Deep, AI assistant, AI glossary extraction, premium AI suggestions, SSO/SCIM, and SLA are outside this offer.
- **Will another AI run replace my team’s edits?** AI translation runs preserve translations that you or a teammate has already edited or reviewed. Use the editor and glossary to keep product names, approved terminology, and human decisions consistent.
- **How are AI words counted and refilled?** Your included Flux AI balance is a one-time, non-expiring pool with no monthly refill. Source words are counted per target language: 10,000 words into five languages uses 50,000 words. Exact translation-memory reuse and human edits are free.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 2 | |
| Real limits | 10 | 5 | |
| Vendor health | 10 | 1 | |
| Passive fit | 15 |  | |
| Bots that would use it | 5 |  | |
| Side-hustle angle | 5 |  | |
| Price/budget fit | 10 | 2 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py transglot` then `python3 qa_scan.py transglot`._
