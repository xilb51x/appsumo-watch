# spOken  
https://appsumo.com/products/spoken/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-07T06:31:35-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Basic at $79.0 (Plus price on listing: $71.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2020-09-01; dates {'start_date': '2026-12-06T21:45:01.766458-06:00', 'end_date': None, 'schema_end_date': '2027-12-07T05:31:35.451377-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Basic** $79.0 (Lifetime Deal): Seats: 1; Custom domain(s): —; Branding kit(s): 1; Storage: 100 GB; Podcast show ("Collection"): 1; Podcast bandwidth: 15 GB/mo; Teams: No
- **Plus** $199.0 (Lifetime Deal): Seats: 3; Custom domain(s): 1; Branding kit(s): 3; Storage: 300 GB; Podcast show ("Collection"): 10; Podcast bandwidth: 45 GB/mo; Teams: Yes
- **Advanced** $499.0 (Lifetime Deal): Seats: 10; Custom domain(s): 10; Branding kit(s): 10; Storage: 1,000 GB; Podcast show ("Collection"): 1000+; Podcast bandwidth: 150 GB/mo; Teams: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `podcasting` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **0** - No API, webhook or MCP mentioned for this deal
- Real limits: **4** - 1/7 entry-tier items are No/0. Key: Seats: 1; Custom domain(s): —; Branding kit(s): 1; Storage: 100 GB
- Vendor health: **2** - 0 reviews; founded 2020-09
- Price/budget fit: **2** - Entry $79 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **How is this different from previous version, Rumble Studio ?** Rumble Studio stopped at the recording — you exported your files and published them elsewhere. spOken carries it through to publishing: forms to collect, the Mixroom to assemble, then a real podcast page, an Apple-validated RSS feed, and your own domain. Transcription included on every tier. The tra
- **Does "lifetime" include the hosting?** Lifetime means the software: every feature you see is yours for good. Hosting is different — bandwidth is a bill we pay every month for as long as your show is online — so your tier includes the same allowance a paying customer on that tier gets, and beyond it you pay our public rate. We'd rather sa
- **Do I have to move my whole podcast to spOken if I have one?** No. The four stages — collect, produce, publish, host — work independently. Plenty of people use spOken (and previously Rumble Studio) only to collect remote interviews and assemble them, then export the finished file to whatever host they already pay for.
- **Is this only for podcasts?** No. The form-and-recording engine is used for research interviews, recruitment screening, UGC campaigns, education and community programs. Podcast publishing is one destination for the audio, not the only reason to collect it.
- **Can I use my own domain?** Yes, on tier 2 and up. Point a domain you already own at your forms or podcast page and we provision the certificate automatically — nothing to configure by hand but the DNS records.
- **Can I work with a team and share my quotas?** Yes. Every tier above Basic includes seats — 3 on tier 2, 10 on tier 3 — and you can add more at €5 or €3 each. Share files, interviews, mixes, branding kits and domains with teammates, with read-only or edit permissions per person. Your allowances are pooled rather than per-person, so you can split

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 0 | |
| Real limits | 10 | 4 | |
| Vendor health | 10 | 2 | |
| Passive fit | 15 |  | |
| Bots that would use it | 5 |  | |
| Side-hustle angle | 5 |  | |
| Price/budget fit | 10 | 2 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py spoken` then `python3 qa_scan.py spoken`._
