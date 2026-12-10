# TikoNote  
https://appsumo.com/products/tikonote/

**Why in this batch:** RADAR (labs); price $59.0 -> $89.0; Plus price $53.1 -> $80.1; rating 5 -> 3.5; tiers [['1 Code', 59.0], ['2 Codes', 118.0], ['3 Codes', 177.0]] -> [['Lifetime', 89.0]]  
**Fetched:** 2026-12-10T12:12:42-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Lifetime at $89.0 (Plus price on listing: $80.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 1
- Rating: 3.50 from 2 reviews; distribution {'1': 0, '2': 1, '3': 0, '4': 0, '5': 1}; questions 8; buyers 10
- Vendor founded: 2025-11-10; dates {'start_date': '2026-11-30T13:31:32.910894-06:00', 'end_date': None, 'schema_end_date': '2027-12-10T11:12:42.257823-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Lifetime** $89.0 (Lifetime Deal): AI notes per day: Unlimited; Quizzes and flashcards: Unlimited

### Pre-fill: overlap and gap
- AppSumo subcategory `skills-learning` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions make but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/2 entry-tier items are No/0. Key: AI notes per day: Unlimited; Quizzes and flashcards: Unlimited
- Vendor health: **0** - 2 reviews, 3.50 avg; founded 2025-11
- Price/budget fit: **2** - Entry $89 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Is this really lifetime access?** Yes. You pay once and keep Pro for as long as TikoNote runs, with no yearly renewal.
- **Does the deal unlock Pro in the iOS and Android apps?** Yes. Redeem your code on the web, then sign in to the TikoNote iOS or Android app with the same account (same Google or Apple login). Pro unlocks there automatically, with no extra purchase. Restart the app if it still shows the free plan.
- **What can I upload?** PDF, Word and PowerPoint files, audio recordings, photos of notes, and YouTube links with captions.
- **Are there daily limits?** No daily limit on AI notes. To keep the service fast for everyone, you can start up to 10 new notes per hour. Quizzes and flashcards are unlimited.
- **Which languages does it support?** Notes and transcription work in 50+ languages.
- **How do I redeem my code?** Click Redeem now, create or log in to your TikoNote account, and paste your code.

### Top Q&A
- 2026-12-08 **q** How close are we to EPUB support?
  - founder: PDF Scanned images support is added now, go try it and let me know how's going...
- 2026-12-07 **Languages** For some reason when i create a note when i leave it on autogenerate it comes out in a language different from the original. Even when i select the language of the video manually when i go to transcript it's still in another language. How do I fix th
  - founder: Hi, thanks for telling us! This was a bug on our side. For some YouTube videos, we picked the wrong language for the transcript, so your notes came out in another language. We just fixed it and it's live now. Please try the same video again (leave it on auto, or pick the video's language). If it still looks wrong, send me the video link here and I'
- 2026-12-07 **Do you even care about privacy?** Your website says: 1. Data Controller TikoNote is operated by [Company Name].
  - founder: Fixed, thank you!
- 2026-11-30 **Ai Notes and Multi-Language** Hello, Could you clarify what the limits on “AI notes” refer to? Does this limit the number of documents I can upload? Are there restrictions on file size or file type? I have an ebook(PDF) written in both English and my local language. Can TikoNote 
  - founder: Hello, thanks for your question! Yes, TikoNote can handle your PDF ebook. It works with PDFs that have normal text, and it also works with scanned PDFs where the pages are images. So you do not need to worry about which type your ebook is. From your PDF, TikoNote can make notes, quizzes, and flashcards for you. If you have more questions about limi
- 2026-12-05 **Support Traditional Chinese and Simplified Chinese?** 
  - founder: Hi, yes! TikoNote supports both Simplified Chinese (简体中文) and Traditional Chinese (繁體中文). Just pick the one you want in the language option when you create a note. Try it with one of your own files and see how it reads. There's a 60 day money-back guarantee through AppSumo, so you can test it with no risk. If you have any other question, I'm happy 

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

_Next: read full Q&A with `python3 qa_fetch.py tikonote` then `python3 qa_scan.py tikonote`._
