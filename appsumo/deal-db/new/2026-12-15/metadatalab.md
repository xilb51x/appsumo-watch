# MetadataLab  
https://appsumo.com/products/metadatalab/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-15T03:50:47-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Pro at $39.0 (Plus price on listing: $35.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 2
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-06-12; dates {'start_date': '2026-12-14T09:31:54.842977-06:00', 'end_date': None, 'schema_end_date': '2027-12-15T02:08:18.965632-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Pro** $39.0 (Lifetime Deal): Images: Unlimited; videos, PDFs, RAW: 100 files a month; Files at once: 10; Largest video/file: 250 MB; API access: No
- **Business** $149.0 (Lifetime Deal): Images: Unlimited; videos, PDFs, RAW: 10,000 files a month; Files at once: 50; Largest video/file: 4 GB; API access: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `digital-asset-management` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **1** - Entry tier says: API access: No
- Real limits: **5** - 1/5 entry-tier items are No/0. Key: Images: Unlimited; videos, PDFs, RAW: 100 files a month; Files at once: 10; Largest video/file: 250 MB
- Vendor health: **0** - 0 reviews; founded 2026-06
- Price/budget fit: **3** - Entry $39 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What is a metadata remover?** A tool that takes the hidden details out of a file: where a photo was taken, who wrote a document, which phone recorded a video, when it was made. The visible content stays the same.
- **Can it remove the AI label from a picture?** It removes the AI data stored inside the file, such as Content Credentials and the IPTC AI tag. It cannot promise a platform won't label a picture, since platforms can also recognise AI images from the pixels.
- **Is it free?** Yes, no account needed. The free plan cleans 5 images a day and 5 videos, PDFs, RAW, Office or audio files a month. Pro is $10 a month for unlimited images.
- **Are my files uploaded to a server?** No. Cleaning runs in your browser, on your own phone or computer. Files are never sent to a server.
- **Which file types can I clean?** Photos (JPEG, PNG, WebP, HEIC, AVIF, GIF, TIFF, SVG), videos (MP4, MOV, M4V, WebM, MKV), PDFs, Word, Excel, PowerPoint, audio (MP3, WAV, FLAC, M4A) and camera RAW (DNG, CR2, CR3, NEF, ARW).
- **Does removing metadata lower the quality?** No. Photos, videos and audio are not re-encoded. Only the metadata parts are removed; the picture, video and sound data is copied as is.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 1 | |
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

_Next: read full Q&A with `python3 qa_fetch.py metadatalab` then `python3 qa_scan.py metadatalab`._
