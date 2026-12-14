# SlideSpark  
https://appsumo.com/products/slidespark/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-13T21:35:30-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: License Tier 1 at $79.0 (Plus price on listing: $71.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-11-14; dates {'start_date': '2026-12-13T15:36:29.653148-06:00', 'end_date': None, 'schema_end_date': '2027-12-13T20:35:29.648949-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **License Tier 1** $79.0 (Lifetime Deal): Decks a month: 10; Top-model decks: None; AI talk-track rewrites: 10 a month; Shorter version of a deck: 10 a month; Share-link views: 500 a month; Requests a month: 1,000; Top-model deck packs: Available
- **License Tier 2** $149.0 (Lifetime Deal): Decks a month: 25; Top-model decks: 3, once; AI talk-track rewrites: 20 a month; Shorter version of a deck: 20 a month; Share-link views: 1,000 a month; Requests a month: 1,000; Top-model deck packs: Available
- **License Tier 3** $249.0 (Lifetime Deal): Decks a month: 40; Top-model decks: 10, once; AI talk-track rewrites: 30 a month; Shorter version of a deck: 30 a month; Share-link views: 2,000 a month; Requests a month: 1,500; Top-model deck packs: Available

### Pre-fill: overlap and gap
- AppSumo subcategory `design-tools` -> capability pool `image_gen` (capability-pools.md section 2)
- Owned tools in that pool (capabilities.csv): Followr [High] Code-based x10 -> 10 Codes; Followr Studio [High] License Tier 3 x1; MagicFit [High] License Tier 4 x1; NinjaTools [High] License Tier 2 x2; Airbrush [Med] Code-based x1; Depositphotos [Med] Code-based x1 -> 1 Code; PhotoGPT AI [Med] License Tier 3 x1; SUPERMACHINE [Med] Code-based x2 -> Plan 1; Generated Photos [Low] Code-based x1; MarkupGo [High] Plan 3 (Code-based x3 -> 3 Codes)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/make but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/7 entry-tier items are No/0. Key: Decks a month: 10; Top-model decks: None; AI talk-track rewrites: 10 a month; Shorter version of a deck: 10 a month
- Vendor health: **0** - 0 reviews; founded 2026-11
- Price/budget fit: **2** - Entry $79 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What does lifetime access mean?** You can use SlideSpark for as long as it is offered, and your tier's monthly decks, AI rewrites and course reviews are guaranteed for 3 years from activation. After that you keep your decks, the editor, templates, .pptx export, shorter versions and share links, and new AI decks use deck packs bought
- **What counts as a deck?** A deck counts 1, and a deck for a slot of 20 minutes or more counts 2. A deck that fails before it reaches the model is not counted, and counts start again on the 1st of each month (UTC).
- **Which model writes my decks?** Your monthly decks are written by Claude Haiku 5.5, our fast model. License Tier 2 adds 3 decks and License Tier 3 adds 10 decks by Claude Opus 5.5, our most careful model, once at activation; they are kept until used, and deck packs add more. If AI use across SlideSpark reaches its daily limit, wri
- **What can I start a deck from?** A PowerPoint, a Word document, a PDF with a text layer, a Zoom, Google Meet or Teams transcript, a YouTube link, an article link, Markdown, HTML or text files, pasted notes or a one-line topic. Files are read in your browser and never uploaded or stored; only the text taken from them is sent.
- **What if a YouTube video has no captions?** SlideSpark reads YouTube videos from their captions. When they can't be read, Tiers 2 and 3 can transcribe the first 20 minutes with AI on a top-model deck, which uses one of the decks added once at activation; Tier 1 does not include AI transcription. Otherwise paste the transcript and you get the 
- **Will it make things up?** It is instructed to stay within your source and not add facts that are not in it; from a bare topic it draws on general knowledge, so check any figures before you present. Every heading, point, note and script line is editable.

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
| Price/budget fit | 10 | 2 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py slidespark` then `python3 qa_scan.py slidespark`._
