# Send & Sign  
https://appsumo.com/products/send-sign/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-10T12:12:17-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Solo at $15.0 (Plus price on listing: $13.5)
- Refund window: 60 days; redeem within: 60 days; max stack: 2
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-12-01; dates {'start_date': '2026-12-09T22:22:30.174489-06:00', 'end_date': None, 'schema_end_date': '2027-12-10T11:12:17.505043-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Solo** $15.0 (Lifetime Deal): Team Seats: 1; Unlimited envelopes: 10/hr fair use; Sequential and Parallel: Up to 10 signers per envelope; Claude drafting: Bring your own API key
- **Team** $45.0 (Lifetime Deal): Team Seats: 5; Unlimited envelopes: 20/hr fair use; Sequential and Parallel: Up to 20 signers per envelope; Claude drafting: 30 drafts a month included

### Pre-fill: overlap and gap
- AppSumo subcategory `e-signatures-legal` -> capability pool `legal_templates` (capability-pools.md section 21)
- Owned tools in that pool (capabilities.csv): Lawtrades Contract Library [Low] Code-based x1

### Auto-scores (0-5)
- API/webhook/MCP in tier: **5** - Entry tier lists: Claude drafting: Bring your own API key
- Real limits: **5** - 0/4 entry-tier items are No/0. Key: Team Seats: 1; Unlimited envelopes: 10/hr fair use; Sequential and Parallel: Up to 10 signers per envelope; Claude drafting: Bring your own API key
- Vendor health: **0** - 0 reviews; founded 2026-12
- Price/budget fit: **4** - Entry $15 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Do my clients need an account to sign?** No. Each signer gets a single-use link. They confirm a 6-digit code sent to their email (or use a passkey they set up earlier), then read and sign in their browser, usually on their phone.
- **Is the free plan actually free?** Yes. Five envelopes a month, your own branding and the full audit certificate, with no credit card and no time limit.
- **What file types can I send?** PDFs and Word (.docx) files. Word files are converted to a PDF you can check before sending. For anything else, export it as a PDF first.
- **Can Claude write the proposal for me?** It can turn your notes, a Word file or an old PDF into a structured, signature-ready document that you review before sending. The text you choose is sent to Anthropic to generate the draft.
- **How do I know a signed document hasn't been changed?** Each finished PDF is digitally sealed and includes a certificate with SHA-256 fingerprints of the original and the signed copy. Every step is recorded in a hash-chained audit trail you can export as JSON.
- **Can I put my own branding on what clients see?** Yes. Each plan includes one brand profile: your business name, logo, colour and welcome note on the signing page. You can edit it at any time, but you can't keep several brands side by side.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 5 | |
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

_Next: read full Q&A with `python3 qa_fetch.py send-sign` then `python3 qa_scan.py send-sign`._
