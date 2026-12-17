# InkEarn: KDP Profit & Amazon Ads Tracker  
https://appsumo.com/products/inkearn/

**Why in this batch:** RADAR (labs); rating None -> 5  
**Fetched:** 2026-12-17T12:17:26-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Author at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: 5.00 from 1 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 1}; questions 2; buyers 4
- Vendor founded: 2026-03-01; dates {'start_date': '2026-12-15T07:38:55.134790-06:00', 'end_date': None, 'schema_end_date': '2027-12-17T11:16:09.907106-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Author** $49.0 (Lifetime Deal): Books tracked daily: 5; Tracked keywords: 50; Research credits/month: 100
- **Bestseller** $99.0 (Lifetime Deal): Books tracked daily: 10; Tracked keywords: 150; Research credits/month: 200
- **Publisher** $149.0 (Lifetime Deal): Books tracked daily: 20; Tracked keywords: 300; Research credits/month: 400

### Pre-fill: overlap and gap
- AppSumo subcategory `paid-ads-retargeting` -> capability pool `ads_mgmt` (capability-pools.md section 18)
- Owned tools in that pool (capabilities.csv): Adsby [Low] License Tier 1 x1; Adscook [Low] License Tier 2 x1; Fraud Blocker [Low] License Tier 3 x1; SpeedPPC [Low] License Tier 1 x1

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions make but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/3 entry-tier items are No/0. Key: Books tracked daily: 5; Tracked keywords: 50; Research credits/month: 100
- Vendor health: **0** - 1 reviews, 5.00 avg; founded 2026-03
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Is this really lifetime access?** Yes. You pay once and keep your plan, including its future updates. Your research credits refresh every month.
- **What do I need to connect?** Your Amazon KDP account and, if you run ads, your Amazon Ads account. Ads connect through Amazon's official sign-in. Royalties sync through our read-only extension for Chrome, Edge or Firefox, so do the setup on a computer. After that you can check your numbers on any device.
- **Do you store my KDP password?** No. KDP royalties sync through a read-only browser extension, so we never see or store your password.
- **Does InkEarn change anything in my Amazon account?** No. InkEarn only reads your data. Ad Coach tells you what to change and why, and you decide what to do.
- **What if I have more books than my plan?** Profit, ads and alerts cover every book you have in every plan. The plan sets how many of your best sellers we check on Amazon every day for rank, price and reviews. You can upgrade any time from your AppSumo account, and the new limits apply right away.
- **What are research credits?** Credits pay for market lookups: search volume, competition, the top books for a keyword, the keywords a book ranks for. Your plan includes a monthly amount, and extra credits can be bought any time and never expire. Lookups on your own books are always free.

### Top Q&A
- 2026-12-16 **Book Tracking** For tier 1 where you can track five books, are you counting each book format (kindle, paperback, hardbound, audio) as a book? Thank you.
  - founder: No. One book counts once, with all its formats: Kindle, paperback, hardcover and audio. Profit is shown for every book and every format, and the 5-book limit is only for daily tracking of rank, price and reviews.
- 2026-12-16 **Can I see profit separately for each marketplace, like US, UK and Germany?** 
  - founder: Yes. Profit is shown by book, format, marketplace and day. Royalties in different currencies are converted, so you also see one total per book.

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

_Next: read full Q&A with `python3 qa_fetch.py inkearn` then `python3 qa_scan.py inkearn`._
