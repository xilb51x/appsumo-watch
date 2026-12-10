# NiroCoder  
https://appsumo.com/products/nirocoder/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-10T12:11:44-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Starter at $69.0 (Plus price on listing: $62.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: 5.00 from 3 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 3}; questions 0; buyers 3
- Vendor founded: 2026-01-01; dates {'start_date': '2026-12-09T10:11:57.733324-06:00', 'end_date': None, 'schema_end_date': '2027-12-10T10:58:00.740384-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Starter** $69.0 (Lifetime Deal): Site Limit: 1; Total AI Credits: 3,600; Monthly AI credits: 100; Months of credits: 36
- **Pro** $139.0 (Lifetime Deal): Site Limit: 5; Total AI Credits: 18,000; Monthly AI credits: 500; Months of credits: 36
- **Agency** $279.0 (Lifetime Deal): Site Limit: 25; Total AI Credits: 90,000; Monthly AI credits: 2500; Months of credits: 36

### Pre-fill: overlap and gap
- AppSumo subcategory `wordpress` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/make but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/4 entry-tier items are No/0. Key: Site Limit: 1; Total AI Credits: 3,600; Monthly AI credits: 100; Months of credits: 36
- Vendor health: **0** - 3 reviews, 5.00 avg; founded 2026-01
- Price/budget fit: **2** - Entry $69 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Is NiroCoder free?** The plugin is free to install. The AI service starts with a free trial: 7 days and 100 credits, whichever runs out first. No card required. After that, a yearly or lifetime license (3 years of credits) adds more AI credits and export. Running what you built never costs a credit.
- **What happens if I run out of AI credits?** You can refill your AI credits anytime to continue building extensions, making changes or fixing issues. All your previously generated extensions will keep working on your website, even when you run out of credits.
- **Do I need an OpenAI or other AI API key?** No. NiroCoder connects to its own AI service. You connect your site with your name and email, paste the key from the verification email, and start building.
- **Do I need to know how to code?** No. You describe what you need and review a plain-language plan. If you do code, every extension is readable PHP in its own folder you can inspect.
- **What happens if an extension breaks my site?** NiroCoder turns it off automatically after the first fatal error and shows what happened, with Fix with AI and Undo last update. As a last resort, you can add a constant to wp-config.php to stop every extension from loading.
- **Is the code checked before it runs?** Yes. The AI service reviews it, and NiroCoder runs its own local check on your server covering syntax, dangerous functions, file access, network calls and option changes, before a build can be activated. Blocked builds never reach your site.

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
| Price/budget fit | 10 | 2 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py nirocoder` then `python3 qa_scan.py nirocoder`._
