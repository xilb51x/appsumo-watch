# Earmix  
https://appsumo.com/products/earmix/

**Why in this batch:** RADAR (labs); rating None -> 5  
**Fetched:** 2026-12-04T06:31:29-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $14.0 (Plus price on listing: $12.6)
- Refund window: 60 days; redeem within: 60 days; max stack: 5
- Rating: 5.00 from 1 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 1}; questions 0; buyers 1
- Vendor founded: 2026-11-04; dates {'start_date': '2026-12-02T08:16:41.421581-06:00', 'end_date': None, 'schema_end_date': '2027-12-04T05:15:11.311262-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $14.0 (Lifetime Deal): licence: 1 Mac
- **2 Codes** $28.0 (Lifetime Deal): licence: 2 Mac
- **3 Codes** $42.0 (Lifetime Deal): licence: 3 Mac
- **4 Codes** $56.0 (Lifetime Deal): licence: 4 Mac
- **5 Codes** $70.0 (Lifetime Deal): licence: 5 Mac

### Pre-fill: overlap and gap
- AppSumo subcategory `music-audio` -> capability pool `music_audio` (capability-pools.md section 4)
- Owned tools in that pool (capabilities.csv): NinjaTools [High] License Tier 2 x2; Beatoven.ai [Med] License Tier 1 x1; finetuning [Med] License Tier 3 x1; Persona Music [Low] License Tier 2 x1

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/1 entry-tier items are No/0. Key: licence: 1 Mac
- Vendor health: **0** - 1 reviews, 5.00 avg; founded 2026-11
- Price/budget fit: **4** - Entry $14 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Does Earmix record or upload my audio?** Only when you press Record, to a file on your Mac. Otherwise it adjusts each app's sound and plays it straight back, and nothing is saved or uploaded.
- **Does it add latency or use much CPU?** Apps you haven't adjusted take the standard macOS path. Adjusted apps add a few milliseconds of processing.
- **What happens if Earmix quits?** Every app goes straight back to its normal output. Your settings come back the next time Earmix opens.
- **How do browser tabs get their own volume?** Install the free Earmix Tabs extension from the Chrome Web Store (Chrome, Edge, Brave, Arc, Vivaldi, Opera) or Firefox Add-ons. In Safari it's built into Earmix, turn it on in Safari Settings Extensions.
- **How does the iPhone app connect?** Turn on Phone remote in Earmix's settings and scan the QR code with the iPhone app. They talk over your own Wi-Fi only, using a private code from the QR that you can reset any time.
- **How does headphone correction work?** Earmix includes measured curves for 52 popular headphones from AutoEq, an open-source project. Choose your model under Devices, Headphone EQ.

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
| Price/budget fit | 10 | 4 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py earmix` then `python3 qa_scan.py earmix`._
