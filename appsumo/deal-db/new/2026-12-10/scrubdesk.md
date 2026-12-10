# ScrubDesk  
https://appsumo.com/products/scrubdesk/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-10T12:12:15-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Solo at $29.0 (Plus price on listing: $26.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 1; buyers 0
- Vendor founded: 2026-12-01; dates {'start_date': '2026-12-08T13:23:02.062042-06:00', 'end_date': None, 'schema_end_date': '2027-12-10T11:12:14.763292-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Solo** $29.0 (Lifetime Deal): Files per batch: 20 files; Team seats: 1 seat; Custom word lists: 3 lists; Labelled Bar & Repeat Box: No; Cleanup summary branding: Standard; Web SDK & Embed Widget: —
- **Team** $69.0 (Lifetime Deal): Files per batch: 50 files; Team seats: 5 seats; Custom word lists: 20 lists; Labelled Bar & Repeat Box: Yes; Cleanup summary branding: Company name; Web SDK & Embed Widget: —
- **Agency** $129.0 (Lifetime Deal): Files per batch: 100 files + ZIP; Team seats: 15 seats; Custom word lists: Unlimited; Labelled Bar & Repeat Box: Yes; Cleanup summary branding: Custom logo; Web SDK & Embed Widget: Up to 5 domains

### Pre-fill: overlap and gap
- AppSumo subcategory `vpn-privacy` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api but the entry-tier list does not confirm it (unverified)
- Real limits: **4** - 1/6 entry-tier items are No/0. Key: Files per batch: 20 files; Team seats: 1 seat; Custom word lists: 3 lists; Labelled Bar & Repeat Box: No
- Vendor health: **0** - 0 reviews; founded 2026-12
- Price/budget fit: **4** - Entry $29 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **How does ScrubDesk AI work without uploading my files?** ScrubDesk runs its AI models locally inside your web browser on your own computer or phone. Documents, photos, and prompt text never leave your device.
- **Can ScrubDesk blur faces as well as sensitive text?** Yes. ScrubDesk automatically detects faces inside photos, screenshots, ID cards, and rendered PDF pages on your device and covers them with Blur, Pixelate, or Solid Black bars.
- **Can I use a whole PDF or Word file in Safe AI Chat?** Yes. Inside Safe AI Chat mode you can drop a PDF, Word (.docx), or text file locally, replace private names with realistic fake ones before pasting into ChatGPT or Claude, and restore real names in one click.
- **Are there monthly AI credit limits on lifetime plans?** No. Because all scanning runs on your own hardware instead of external cloud GPUs, every lifetime tier includes unlimited AI scans with zero monthly credits.
- **Can anyone copy or uncover hidden text from an exported PDF?** No. ScrubDesk burns black bars and blurs directly into the output page image and strips selectable text layers and document metadata before saving.
- **What happens if my team grows past my current tier limits?** You keep full access to every feature in your purchased tier for life. Whenever you need more batch capacity or team seats, you can upgrade between Solo (1 seat), Team (5 seats), and Agency (15 seats) through AppSumo.

### Top Q&A
- 2026-12-09 **Interesting feature** Hello Rahuman, interesting functionality of ScrubDesk, however, you mention that your tool can permanently insert solid bars to remove hidden text layers and file properties, so that nothing can be copied or discovered, however in a test I performed 
  - founder: Hey Gilmezai, thanks for testing ScrubDesk so closely and flagging this! First, just to put your mind at ease on the security side: once you download a cleaned PDF, none of the original text layer or file metadata stays behind. ScrubDesk flattens each page into a brand-new image and burns the solid black bars directly into the pixels, so nothing ca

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

_Next: read full Q&A with `python3 qa_fetch.py scrubdesk` then `python3 qa_scan.py scrubdesk`._
