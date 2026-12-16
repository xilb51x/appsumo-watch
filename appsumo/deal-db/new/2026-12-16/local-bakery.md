# Local Bakery  
https://appsumo.com/products/local-bakery/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-16T00:09:06-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Free at $59.0 (Plus price on listing: $53.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 1
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 1; buyers 2
- Vendor founded: 2026-11-01; dates {'start_date': '2026-12-15T13:05:37.059728-06:00', 'end_date': None, 'schema_end_date': '2027-12-15T23:09:05.733630-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Free** $59.0 (Lifetime Deal): Watermark-free exports: Yes; Support: Community

### Pre-fill: overlap and gap
- AppSumo subcategory `ai-video` -> capability pool `video_gen` (capability-pools.md section 3)
- Owned tools in that pool (capabilities.csv): FlexClip [High] Code-based x2 -> Plan 2; Followr Studio [High] License Tier 3 x1; MagicFit [High] License Tier 4 x1; NinjaTools [High] License Tier 2 x2; QuickReel [High] License Tier 4 x1; Steve.AI [Med] License Tier 2 x1; Inksprout [Low] Code-based x1

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/2 entry-tier items are No/0. Key: Support: Community
- Vendor health: **0** - 0 reviews; founded 2026-11
- Price/budget fit: **3** - Entry $59 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What is Local Bakery?** Local Bakery is a desktop studio that generates, edits, recasts, scores and publishes AI video. It runs on macOS, Windows and Linux, and your projects, media and settings stay on your computer.
- **What hardware do I need?** For local generation you need an NVIDIA card with 24 GB of VRAM or more, an Intel Arc Pro B60 or B70, or an Apple Silicon Mac. Without one, you can rent a GPU from inside the app or use cloud models on your own API keys.
- **Which AI models does it run?** Locally: MiniMax-H3, LTX 2.5, Wan 2.1 and 2.2 for video, Flux.1, Qwen-Image and SDXL for images, MiniMax Music 3 and YuE2 for music, and Whisper and Kokoro for captions and voice. On your own keys: Veo 3.1, Kling 4.0, Seedance 2.5, Runway Gen-4.5, Luma Ray 3.2, ElevenLabs and more, across 14 provide
- **Are my files uploaded anywhere?** Not unless you send them. Local generation happens on your machine. If you choose a cloud model, a rented GPU or a publishing destination, the material for that job goes to that service under your own account.
- **Can I use my ComfyUI checkpoints, LoRAs and workflows?** Yes. You can bring any ComfyUI-compatible checkpoint, LoRA or workflow from Hugging Face, Civitai or a URL, and recipes can run a custom ComfyUI workflow as a step.
- **Can it post to social media for me?** Yes. Local Bakery queues and schedules posts directly to 14 social platforms and delivers ad creative to 14 ad platforms. Automated posts wait for your approval unless you turn that off.

### Top Q&A
- 2026-12-15 **Intel card?** Hello, It will work on Intel Arc 140T GPU (16GB)?
  - founder: Yes, Local Bakery will run on your PC, but the Arc 140T can't run the video models locally. It's integrated graphics, so the 16GB is shared with your system memory, and the local models need a graphics card with 24GB or more (NVIDIA, or Intel Arc Pro B60/B70). You can still make videos in two ways: - API models: connect your own key from fal, Googl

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

_Next: read full Q&A with `python3 qa_fetch.py local-bakery` then `python3 qa_scan.py local-bakery`._
