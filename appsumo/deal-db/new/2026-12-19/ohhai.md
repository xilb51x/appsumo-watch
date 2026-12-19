# Ohhai  
https://appsumo.com/products/ohhai/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-19T06:32:29-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $29.0 (Plus price on listing: $26.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 1
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-10-15; dates {'start_date': '2026-12-18T13:17:43.882148-06:00', 'end_date': None, 'schema_end_date': '2027-12-19T05:32:29.019103-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $29.0 (Lifetime Deal): Ohhai Pro plan: Yes; Clean typing: Yes; Talk and type: Yes; Translate: 40+ languages; Reply drafts: No daily limit; Lifetime access: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `voice-dictation` -> capability pool `transcription_summaries` (capability-pools.md section 11)
- Owned tools in that pool (capabilities.csv): RecapioGPT [Med] Code-based x1; IKI.AI [Low] License Tier 2 x1; Laxis [Low] License Tier 1 x1; Meetgeek [Low] License Tier 1 x1; PodNotes [Low] Code-based x2 -> Starter Plan

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api but the entry-tier list does not confirm it (unverified)
- Real limits: **4** - 1/6 entry-tier items are No/0. Key: Translate: 40+ languages; Reply drafts: No daily limit
- Vendor health: **0** - 0 reviews; founded 2026-10
- Price/budget fit: **4** - Entry $29 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What is Ohhai?** Ohhai is an AI keyboard for iPhone, with a Mac app. It turns rushed typing into clean, professional text, translates your reply into 40+ languages, turns speech into clean text, and drafts three replies to the message on screen. It is built for people who answer clients and colleagues from their pho
- **How does Ohhai read my chat?** A Shortcut takes a screenshot of the chat you are in when you press the Action Button or double-tap the back of your iPhone. The text is read on your iPhone and the screenshot never leaves the phone. Only the text is sent to draft replies, and Ohhai doesn't store it.
- **Does Ohhai send my messages?** No. Ohhai types a draft. You choose what to send and you send it yourself.
- **Does the Ohhai keyboard record what I type?** No. Each phrase you type with Messy typing on is sent to Ohhai's server to be cleaned, then discarded. Nothing is sent from password fields, and clean typing stays off in card and code fields.
- **Which apps does it work in?** Most apps where you type: email, Slack, WhatsApp, LinkedIn, Messages and more. iPhone does not allow other keyboards in password fields.
- **Can I use my own API key?** Yes. You can use Ohhai's AI, which needs no setup, or your own OpenAI or Anthropic API key.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 2 | |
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

_Next: read full Q&A with `python3 qa_fetch.py ohhai` then `python3 qa_scan.py ohhai`._
