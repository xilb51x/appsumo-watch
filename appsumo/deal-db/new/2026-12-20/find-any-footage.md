# Find Any Footage  
https://appsumo.com/products/find-any-footage/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-20T06:31:42-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Pro 100 at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 2
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-11-11; dates {'start_date': '2026-12-20T00:23:05.187164-06:00', 'end_date': None, 'schema_end_date': '2027-12-20T05:31:41.536573-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Pro 100** $49.0 (Lifetime Deal): Clip downloads/mo: 100
- **Pro 300** $99.0 (Lifetime Deal): Clip downloads/mo: 300

### Pre-fill: overlap and gap
- AppSumo subcategory `digital-asset-management` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions mcp but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/1 entry-tier items are No/0. Key: Clip downloads/mo: 100
- Vendor health: **0** - 0 reviews; founded 2026-11
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Is the footage AI-generated?** No. Every result is a shot from a real film in a public archive: the Prelinger Archives, NASA's Image and Video Library, US government films at the Internet Archive, DVIDS and Wikimedia Commons. AI is used only to describe each shot so it can be found by search.
- **Can I use the clips in my YouTube videos?** Yes, the films are public domain in the United States, including for commercial use. Each result shows the licence and source field it was read from, plus a credit line. Some NASA videos have licensed-music soundtracks; those clips are muted and marked.
- **What about Content ID claims?** Public-domain footage can still be claimed automatically by companies that re-upload it. Claims are disputable: keep the credit lines and source links Find Any Footage gives you, and see the Content ID guide for how to dispute.
- **How is this different from searching the archives myself?** Archives let you search films by title. Find Any Footage searches inside them, shot by shot, and returns the exact seconds that match with a preview, so you don't scrub through a 15-minute reel to find an 8-second shot.
- **What do I get with this deal?** Lifetime access with 100 or 300 trimmed clip downloads a month, depending on your tier, plus shot search, previews, credit lines and your download history. Studio features, such as source reports, are not included.
- **Do I need Claude or ChatGPT to use it?** No. Search, previews and downloads all work on the website. If you write with Claude, ChatGPT, Claude Code, Cursor or another MCP app, you can also add Find Any Footage there and search without leaving the chat.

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

_Next: read full Q&A with `python3 qa_fetch.py find-any-footage` then `python3 qa_scan.py find-any-footage`._
