# Eddocu  
https://appsumo.com/products/eddocu/

**Why in this batch:** RADAR (labs); rating None -> 3  
**Fetched:** 2026-12-11T06:31:24-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 1
- Rating: 3.00 from 1 reviews; distribution {'1': 0, '2': 0, '3': 1, '4': 0, '5': 0}; questions 1; buyers 2
- Vendor founded: 2026-04-16; dates {'start_date': '2026-12-08T15:02:40.481245-06:00', 'end_date': None, 'schema_end_date': '2027-12-11T05:31:24.223596-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $49.0 (Lifetime Deal): plan for life: Pro; AI credits a month: 100; Storage: 100 GB; File imports a month: 500; AI document creation: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `pdf-editor` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/mcp but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/5 entry-tier items are No/0. Key: plan for life: Pro; AI credits a month: 100; Storage: 100 GB; File imports a month: 500
- Vendor health: **0** - 1 reviews, 3.00 avg; founded 2026-04
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Does it edit my Word and PowerPoint files, or convert them?** It edits the file itself. Every word, image, chart and shape stays editable, and you export back to the same format: DOCX, PPTX or PDF.
- **Is this really lifetime access?** Yes. You pay once and keep every feature and limit in your plan for good.
- **Does it work offline?** Yes. The Mac, Windows, Linux and Android apps run every converter and document tool on your device without a connection. Only AI chat and cloud sync need one. The web app needs a connection to load.
- **Is my work private?** Your documents are encrypted in transit and at rest, stay private unless you share them, and are never sold or used to train models. You can export or delete them, or your account, at any time.
- **Which devices does it run on?** Native apps for macOS, Windows, Ubuntu and other Linux, and Android, plus a web app for any modern browser. Sign in and the same library opens on each of them.
- **Is the Mac App Store app the same?** It is the same editor with the same offline core: it opens, edits and converts files on your Mac, also offline, with no account. Coding agents, your own API keys and MCP servers are only in the Mac app from the download page.

### Top Q&A
- 2026-12-09 **Query regarding own AI Usage?** you state Already pay for Claude Code, Codex or Gemini CLI? Use them inside the Eddocu desktop apps on your own plan, with no Eddocu credits. So is this BYOK at no extra cost? How does the integration with the desktop application work with Claude for
  - founder: Hi! Thanks for the questions. Here's how it works: 1. Is it BYOK at no extra cost? Even simpler than BYOK (bring your own API key). If you already use Claude Code, Codex or Gemini CLI on your computer, Eddocu uses that subscription directly. There's no key to paste and nothing extra to pay us: those chats use no Eddocu credits, and you keep paying 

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

_Next: read full Q&A with `python3 qa_fetch.py eddocu` then `python3 qa_scan.py eddocu`._
