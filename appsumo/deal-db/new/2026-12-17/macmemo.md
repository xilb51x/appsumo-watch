# MacMemo  
https://appsumo.com/products/macmemo/

**Why in this batch:** RADAR (labs); end date None -> 2026-12-19T18:00:00Z  
**Fetched:** 2026-12-17T06:31:43-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Macmemo at $19.0 (Plus price on listing: $17.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 1
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 1; buyers 2
- Vendor founded: 2026-11-11; dates {'start_date': '2026-11-15T22:18:36-06:00', 'end_date': '2026-12-19T12:00:00-06:00', 'schema_end_date': None, 'timer_reason': None, 'timer_end_date': None}; ending soon: True
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Macmemo** $19.0 (Lifetime Deal): Personal Macs: Yes; App and file launcher: Yes; Plain-English file search: Yes; Clipboard history: Yes; Snippets: Yes; AI rewrite on selection: Yes; AI providers (own key): Yes; Custom AI commands: Yes; Ask your screen: Yes; Voice dictation: Yes; Window snapping: Yes; Device switching: Yes; Math and currency: Yes; Colour picker: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `workflow-automation` -> capability pool `automation_glue` (capability-pools.md section 20)
- Owned tools in that pool (capabilities.csv): Activepieces [Med] License Tier 3 x1; ZeroWork [Med (High once hosted)] License Tier 3 x1; Twidget.io [Med] Business Plan (Code-based x3 -> 3 Codes); Toone [unrated] Toone Pro lifetime; AnyOAuth [unrated] Agency lifetime (3 codes)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **0** - No API, webhook or MCP mentioned for this deal
- Real limits: **5** - 0/17 entry-tier items are No/0. Key: Personal Macs: Yes; App and file launcher: Yes; Plain-English file search: Yes; Clipboard history: Yes
- Vendor health: **0** - 0 reviews; founded 2026-11
- Price/budget fit: **4** - Entry $19 vs ~$100 November discretionary (no business tool budget); refund 60 days
- Unanswered top questions: 1

### FAQ (first 6)
- **Do I need an AI key?** No. The launcher, clipboard, snippets, windows, device controls and dictation work without one, and AI commands appear once you paste a key.
- **Which AI providers work?** Anthropic, OpenAI, Google Gemini, OpenRouter and local models through Ollama. Paste a key and MacMemo detects the provider.
- **Where is my AI key stored?** In the macOS Keychain on your Mac. Requests go straight from your Mac to the provider, never through our servers.
- **What will AI cost me?** You pay your AI provider directly at their rates for what you use, and local models through Ollama cost nothing.
- **How does dictation work?** Hold fn, speak and let go. Apple's on-device speech model writes the text where your cursor is, offline.
- **What permissions does it ask for?** Accessibility, Microphone and Clipboard during a one-minute setup, plus Bluetooth and Screen if you want those features. Nothing pops up later.

### Top Q&A
- 2026-11-28 **Can MacMemo clean up Brazilian Portuguese dictation without changing technical terms?** I like the idea of dictating and editing from the same launcher. Brazilian developers often mix accented Portuguese with English terms in a single message. Can the writing tools preserve terms like pull request and deploy while fixing the surrounding
  - (no founder reply)

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 0 | |
| Real limits | 10 | 5 | |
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

_Next: read full Q&A with `python3 qa_fetch.py macmemo` then `python3 qa_scan.py macmemo`._
