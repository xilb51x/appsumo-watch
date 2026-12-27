# ClearCrowds  
https://appsumo.com/products/clearcrowds/

**Why in this batch:** now ENDING SOON  
**Fetched:** 2026-12-27T06:31:47-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: License Tier 1 at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: 5.00 from 3 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 3}; questions 11; buyers 32
- Vendor founded: 2025-08-29; dates {'start_date': '2026-11-20T12:01:05-06:00', 'end_date': '2027-01-10T23:59:59-06:00', 'schema_end_date': None, 'timer_reason': {'reason': 'General access ending', 'messaging': {'extra_large': 'Deal ends in', 'large': 'Deal ends in', 'medium': 'Deal ends in', 'small': 'Deal ends in', 'info_tip': "This deal is only in our store for a limited time. Don't miss out!"}, 'sale_ends_at': None}, 'timer_end_date': None}; ending soon: True
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **License Tier 1** $49.0 (Lifetime Deal): Points per month: 200; Approximate 2-point edits per month: 100; Member-exclusive templates: No; Multi-image editor: No; OpenAI BYOK: No; Batch photo editor: No; Full template library: No
- **License Tier 2** $159.0 (Lifetime Deal): Points per month: 750; Approximate 2-point edits per month: 375; Member-exclusive templates: No; Multi-image editor: Yes; OpenAI BYOK: No; Batch photo editor: Yes; Full template library: No
- **License Tier 3** $199.0 (Lifetime Deal): Points per month: 1,500; Approximate 2-point edits per month: 750; Member-exclusive templates: Yes; Multi-image editor: Yes; OpenAI BYOK: Yes; Batch photo editor: Yes; Full template library: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `photo-editing` -> capability pool `image_gen` (capability-pools.md section 2)
- Owned tools in that pool (capabilities.csv): Followr [High] Code-based x10 -> 10 Codes; Followr Studio [High] License Tier 3 x1; MagicFit [High] License Tier 4 x1; NinjaTools [High] License Tier 2 x2; Airbrush [Med] Code-based x1; Depositphotos [Med] Code-based x1 -> 1 Code; PhotoGPT AI [Med] License Tier 3 x1; SUPERMACHINE [Med] Code-based x2 -> Plan 1; Generated Photos [Low] Code-based x1; MarkupGo [High] Plan 3 (Code-based x3 -> 3 Codes)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/make but the entry-tier list does not confirm it (unverified)
- Real limits: **2** - 5/7 entry-tier items are No/0. Key: Points per month: 200; Approximate 2-point edits per month: 100; Member-exclusive templates: No; Multi-image editor: No
- Vendor health: **0** - 3 reviews, 5.00 avg; founded 2025-08
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Is this really lifetime access?** Yes. Your one-time purchase gives you lifetime access to the features included in your AppSumo tier. Future feature updates follow the ClearCrowds Premium plan, while your monthly points and tier limits remain the AppSumo amounts shown here.
- **How do points work?** Your tier includes 200, 750, or 1,500 points each month. A standard 2-point edit uses 2 points; some edits cost 4 or more, so the number of edits depends on what you use.
- **How does ClearCrowds remove objects from photos?** ClearCrowds uses AI to remove the areas you select, then fills the missing background with generated detail. Results vary with scene complexity, image quality, and the size of the removed object.
- **What file formats are supported?** ClearCrowds supports JPG, PNG, and WebP, and the app shows current upload limits and export options while you edit.
- **Can I use ClearCrowds for product, listing, or social photos?** Yes. ClearCrowds is built for product, travel, portrait, and real estate cleanup, and every tier includes unlimited HD downloads with no watermark.
- **What does BYOK mean in Tier 3?** Tier 3 lets you bring your own OpenAI API key and use it inside ClearCrowds, alongside the batch editor and full template library.

### Top Q&A
- 2026-11-14 **Can it remove text and logos from product photos for marketplace listings?** Removing people and unwanted text in one step is useful beyond travel photos. In Brazil, sellers on marketplaces like Mercado Livre need clean product photos, and supplier images often come with text or logos on them. Does ClearCrowds handle batch ed
  - founder: Yes. ClearCrowds supports batch editing for product photos on AppSumo Tiers 2 and 3. You can apply the same edit across a set of Mercado Livre listing photos and compare each result with its original before downloading. [Batch Photo Editor](https://www.clearcrowds.com/features/batch-photo-editor) For supplier images you have to edit, Remove Text wo
- 2026-11-27 **Resolution Reduction Issue** Has the issue with reduced resolution been completely fixed across all tools?
  - founder: Hi! We’ve fixed the issue that caused supported photo edits, including crowd removal, to save at a smaller size. To keep your photo’s original pixel dimensions, turn on Settings → Original image quality before editing, then choose HD with no watermark when downloading. Some tools intentionally change the dimensions. Crop and Resize use the size you
- 2026-11-13 **Do you have MCP server connector? Can MCP/API use credits or not?** Do you have MCP server connector? Can MCP/API use credits or not? Or API /MCP is the other payment method?
  - founder: Yes! We support both MCP and API integrations, and we’ll also be launching a Codex plugin soon. Please note that MCP and API usage consumes API credits, which can be purchased separately through our API Platform. Currently, subscription credits cannot be used for MCP or API requests.
- 2026-11-17 **Why is so much image quality lost with every editing option?** I paid for Tier 3, but I’ve noticed a major problem: photographs lose substantial resolution with every edit, including object or crowd removal. This is clearly visible when zooming in. Although I selected the setting to preserve the original resolut
  - founder: We’ve fixed the resolution issue and added BMP downloads. Previously, ClearCrowds compressed images by default to speed up AI editing. To try the fix, go to My Profile → Settings → Original image quality and turn it on. Then re-upload your original photo and run the edit again. With this setting on, ClearCrowds skips the default compression and pre
- 2026-11-16 **HD 360 Images** I am testing it and is there a way to keep the same size image when I download the images. It will be a lot smaller and for 360 tour i will get unsharp result, nice clean but unsharp. I upload 5900 px image and clean it and when I download it i get 1
  - founder: open Settings page (https://app.clearcrowds.com/app/settings) , and turn on Original image quality. ClearCrowds will use the original upload file whenever possible, so large photos may take a little longer to load

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 2 | |
| Real limits | 10 | 2 | |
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

_Next: read full Q&A with `python3 qa_fetch.py clearcrowds` then `python3 qa_scan.py clearcrowds`._
