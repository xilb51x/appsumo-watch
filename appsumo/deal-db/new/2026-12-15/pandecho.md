# Pandecho  
https://appsumo.com/products/pandecho/

**Why in this batch:** RADAR (labs); rating None -> 5  
**Fetched:** 2026-12-15T03:50:49-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Solo at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: 5.00 from 1 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 1}; questions 7; buyers 10
- Vendor founded: 2026-03-03; dates {'start_date': '2026-08-04T16:05:28.543554-05:00', 'end_date': None, 'schema_end_date': '2027-12-15T02:50:49.037053-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Solo** $49.0 (Lifetime Deal): Device License: 1
- **Team** $119.0 (Lifetime Deal): Device License: 3
- **Business** $349.0 (Lifetime Deal): Device License: 10

### Pre-fill: overlap and gap
- AppSumo subcategory `ai-notetakers` -> capability pool `transcription_summaries` (capability-pools.md section 11)
- Owned tools in that pool (capabilities.csv): RecapioGPT [Med] Code-based x1; IKI.AI [Low] License Tier 2 x1; Laxis [Low] License Tier 1 x1; Meetgeek [Low] License Tier 1 x1; PodNotes [Low] Code-based x2 -> Starter Plan

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions mcp/webhook but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/1 entry-tier items are No/0. Key: Device License: 1
- Vendor health: **0** - 1 reviews, 5.00 avg; founded 2026-03
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Is Pandecho private? Does it send my meetings to the cloud?** Transcription runs 100% on your computer with an on-device model — your audio is never uploaded. For summaries and chat you choose: a fully local model (nothing leaves your device) or, optionally, your own ChatGPT account. There are no Pandecho servers in the middle and no meeting bots.
- **Does Pandecho use a meeting bot that joins my calls?** No. Pandecho captures system and microphone audio locally on your computer. No bot joins the meeting, so other participants see nothing and you don't need anyone's permission to take notes.
- **What's a good private alternative to Otter, Fireflies, Granola, or Fathom?** Pandecho is a local-first alternative to cloud meeting-notes tools: on-device transcription, no bots joining calls, and a one-time license instead of a monthly subscription. It works on macOS and Windows.
- **Does Pandecho work offline?** Yes. With the on-device model, transcription and summaries run with no internet connection. Only the optional ChatGPT summary mode requires a connection.
- **Which platforms and languages does Pandecho support?** Pandecho runs on macOS (Apple Silicon) and Windows. On-device transcription uses Parakeet V3, which supports English and major European languages.
- **Helpful links** - Blog - Agents - Kamal Kannan Sankarraj

### Top Q&A
- 2026-09-06 **BOYK** Hello, do I need to use BOYK, or does this work with its own agent? If so, what are the limits?
  - founder: Hi capicho, no key needed. Pandecho ships with its own AI built in: transcription and the note summaries both run on models bundled with the app, entirely on your device. Because nothing runs in the cloud, there are no usage limits, no credits, and no metering. Record as many meetings as you like; the only limit is your disk space. BYOK is optional
- 2026-09-05 **Contingency Planning** If your company or licensing servers were permanently shut down, would an already-activated lifetime-license installation continue working indefinitely without contacting your servers? If I later needed to reinstall Windows or move to a replacement c
  - founder: Hi eddie227, great questions, and the kind I'm happy to answer precisely because the architecture was built for this. 1) Yes. Activation talks to my server exactly once and the app never contacts the licensing server again for validation, so an already-activated install keeps working indefinitely, fully offline, even if my servers vanished. 2) Hone
- 2026-09-02 **Does it only work with Zoom, Meet, or Teams?** Could you please confirm if it works with Meet Hour? It is an application similar to Zoom and Meet that I acquired here on AppSumo, or does it only work with in-person meetings, Zoom, Meet, or Teams? If it currently does not work with Meet Hour, do y
  - founder: Hi Gilmezai, Pandecho isn't limited to Zoom, Meet, or Teams. It doesn't join your calls with a bot or plug into any specific platform. Instead it records your microphone and your computer's audio directly on your device, then transcribes and summarizes locally. That means it works with Meet Hour out of the box, whether you run it as a desktop app o
- 2026-08-13 **Contact ?** Hi, What is your contact email? I have some questions and can't figure out how to email.
  - founder: Hi Vincent, sorry for the slow reply here. You can reach me directly at kamal@pandecho.com and I answer personally, usually within a day. There's also an "Email support" button inside the app under Settings > About that pre-fills everything for you. Looking forward to your questions!
- 2026-08-26 **several questions :)** Hi Kamal, I'm considering Pandecho for our leadership development business and want to connect it to Flowlu CRM via Make.com. My ideal workflow is: **Meeting ends → Pandecho summary/action items → webhook to Make → Make identifies the client → summar
  - founder: Hi, great questions. This is exactly the workflow Pandecho's webhooks were built for. Point by point: 1. What the webhook sends: When a meeting finishes processing, Pandecho POSTs a JSON payload (meeting.processed) containing the meeting title, your typed notes, the AI summary in markdown (action items are included in it as checkbox lines, easy to 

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

_Next: read full Q&A with `python3 qa_fetch.py pandecho` then `python3 qa_scan.py pandecho`._
