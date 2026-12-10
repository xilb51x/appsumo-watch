# Securely Verify  
https://appsumo.com/products/securely-verify/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-10T12:12:16-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2025-03-02; dates {'start_date': '2026-12-09T20:52:10.120162-06:00', 'end_date': None, 'schema_end_date': '2027-12-10T11:12:15.772021-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $49.0 (Lifetime Deal): Monthly verifications: 25; Document requests: 15; Team members: 2; API and webhooks: No; Sanctions monitoring: No; Retry requests: No
- **2 Codes** $98.0 (Lifetime Deal): Monthly verifications: 50; Document requests: 40; Team members: 4; API and webhooks: Yes; Sanctions monitoring: No; Retry requests: Yes
- **3 Codes** $147.0 (Lifetime Deal): Monthly verifications: 100; Document requests: 80; Team members: 8; API and webhooks: Yes; Sanctions monitoring: Yes; Retry requests: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `vpn-privacy` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **1** - Entry tier says: API and webhooks: No
- Real limits: **3** - 3/6 entry-tier items are No/0. Key: Monthly verifications: 25; Document requests: 15; Team members: 2; API and webhooks: No
- Vendor health: **0** - 0 reviews; founded 2025-03
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What's included for life, and could anything become paid later?** Everything listed for your code tier stays included for life, and face match, the live face check and sanctions screening are part of every verification with no add-ons. If you need more volume than 3 codes give you, you can move to one of our regular plans at any time.
- **What counts toward my monthly limit, and what happens when I reach it?** A verification counts once your customer submits it, and links that expire, are cancelled or are never finished don't count. At the limit there are no overage charges: new verifications pause until your limit resets next month, or you can stack another code to move up a tier.
- **What does my customer need, and which IDs are accepted?** A smartphone with a camera and a US driver's license, US state ID card or US passport, with nothing to install because the link opens in the phone's browser. Customers allow camera, microphone and location, and checks done from outside the US are flagged for your team to review.
- **How does it hold up against deepfakes and fake videos?** Customers complete a live face check on their own phone with random head movements and a spoken code shown only at that moment, which a pre-recorded or generated video can't predict. Anti-spoofing, photo-origin, virtual-camera, emulator and repeat-identity checks add warnings your reviewer sees in o
- **How is Securely Verify different from Persona?** It's built for small and mid-sized US businesses to run themselves: you send a verification link from the dashboard on day one, without a sales call or a developer. Each case keeps the ID, selfie match, recorded face check, sanctions result and audit trail together for your reviewer.
- **Do I need a developer, and can it connect to my systems?** No: create a request in the dashboard and send the link by email, text or WhatsApp, or invite a list of people at once from a CSV. With 2 or more codes, the REST API and signed webhooks connect verifications to your own systems.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 1 | |
| Real limits | 10 | 3 | |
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

_Next: read full Q&A with `python3 qa_fetch.py securely-verify` then `python3 qa_scan.py securely-verify`._
