# langbro  
https://appsumo.com/products/langbro/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-10T12:11:29-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $44.0 (Plus price on listing: $39.6)
- Refund window: 60 days; redeem within: 60 days; max stack: 1
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-11-01; dates {'start_date': '2026-12-07T13:03:19.998144-06:00', 'end_date': None, 'schema_end_date': '2027-12-10T11:11:29.015695-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $44.0 (Lifetime Deal): Mac activations: 1; Automatic correction: Yes; Personal dictionary: Yes; Offline correction: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `workflow-automation` -> capability pool `automation_glue` (capability-pools.md section 20)
- Owned tools in that pool (capabilities.csv): Activepieces [Med] License Tier 3 x1; ZeroWork [Med (High once hosted)] License Tier 3 x1; Twidget.io [Med] Business Plan (Code-based x3 -> 3 Codes)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **0** - No API, webhook or MCP mentioned for this deal
- Real limits: **5** - 0/4 entry-tier items are No/0. Key: Mac activations: 1
- Vendor health: **0** - 0 reviews; founded 2026-11
- Price/budget fit: **3** - Entry $44 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Does langbro send my typed text anywhere?** No. langbro processes everything locally on your Mac and sends 0 bytes of your text over the network. Only anonymous usage stats (install ID, build number, macOS version, fix count) are sent during update checks, and you can turn that off.
- **What permissions does langbro need?** Only Accessibility. It does not require Input Monitoring or network access to function.
- **How many keyboard layouts does langbro support?** Around 250 macOS layouts, since langbro reads the character table directly from macOS rather than needing per-language support.
- **Will langbro mess with my passwords or technical commands?** No. It cannot see input in secure fields, and it learns words you type twice (like kubectl or names) so it stops correcting them.
- **How do I undo a fix langbro made?** Tap the Option key once right after a fix to restore the original text and layout.
- **Does langbro work with languages like Japanese, Chinese or Korean?** No, those use input methods which langbro leaves alone. Languages without macOS dictionaries, like Kazakh, Georgian and Armenian, start auto-correcting once you've typed the word correctly twice.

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
| Price/budget fit | 10 | 3 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py langbro` then `python3 qa_scan.py langbro`._
