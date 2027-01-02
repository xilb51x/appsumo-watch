# HTML Pub  
https://appsumo.com/products/html-pub/

**Why in this batch:** end date 2027-01-01T18:00:00Z -> 2027-01-05T05:59:59Z  
**Fetched:** 2027-01-02T06:31:39-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Tier 1 (Starter) at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 2
- Rating: 3.67 from 3 reviews; distribution {'1': 1, '2': 0, '3': 0, '4': 0, '5': 2}; questions 17; buyers 63
- Vendor founded: 2012-01-28; dates {'start_date': '2027-01-01T12:00:01-06:00', 'end_date': '2027-01-04T23:59:59-06:00', 'schema_end_date': None, 'timer_reason': {'reason': 'Plus access ending', 'messaging': {'extra_large': 'Plus access ends in', 'large': 'Plus access ends in', 'medium': 'Plus access ends in', 'small': 'Plus access ends in', 'info_tip': "Plus members, this is your last chance to grab this exclusive deal before it's gone!"}, 'sale_ends_at': None}, 'timer_end_date': None}; ending soon: True
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Tier 1 (Starter)** $49.0 (Lifetime Deal): Pages: 5; AI Credits per month: 1,000; Assets per Page: Up to 50; Total Storage: 1 GB; API Access: No
- **Tier 2 (Pro)** $139.0 (Lifetime Deal): Pages: 25; AI Credits per month: 3,000; Assets per Page: Unlimited; Total Storage: 5 GB; API Access: Yes; Blogs: 1; Pro Analytics: 90 days

### Pre-fill: overlap and gap
- AppSumo subcategory `website-builders` -> capability pool `landing_pages` (capability-pools.md section 14)
- Owned tools in that pool (capabilities.csv): FlexiFunnels [High] License Tier 4 x1; Pagemaker [High] License Tier 3 x1; Claritee [Low] Code-based x1 -> 1 Code; AI SiteForger [unrated] Tier 4 (4 codes)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **1** - Entry tier says: API Access: No
- Real limits: **4** - 1/5 entry-tier items are No/0. Key: Pages: 5; AI Credits per month: 1,000; Assets per Page: Up to 50; Total Storage: 1 GB
- Vendor health: **1** - 3 reviews, 3.67 avg; founded 2012-01
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days
- Unanswered top questions: 3

### FAQ (first 6)
- **What happens to my pages if I cancel or downgrade?** Free plan pages are drafts that never expire since they're not published. If you cancel a paid plan, your published pages go offline but your content is saved, and you can resubscribe to bring them back online.
- **What are AI credits and how do they work?** AI credits power the built-in AI editor. One credit is roughly one AI-assisted edit or page generation. Each AppSumo tier includes a monthly AI credit allocation that renews automatically.
- **What is the MCP connector?** MCP (Model Context Protocol) connects HTML Pub directly to AI tools like Claude, ChatGPT, n8n, and Make so your AI can create and update pages without copy-pasting HTML. It's included on every plan.
- **Can I use my own domain?** Yes. Every AppSumo tier includes 1 custom domain. Point a CNAME record to HTML Pub and SSL is handled automatically.
- **Is my HTML code secure?** Uploaded HTML is served in an isolated context separate from the dashboard, with Content Security Policy headers and scanning for phishing or malware indicators. HTML is served as-is without sanitization.
- **What are the file size limits?** The maximum file size for HTML uploads is 10MB. Larger media files should be hosted externally on a CDN and linked from the HTML.

### Top Q&A
- 2026-11-27 **can you share how this offer can work with your actual leadpages offer? I built my site** on leadpages during covid but was forced to move it earlier this year which has been a nightmare. So I'm trying to figure out why I should return to leadpages for my main site. My site is currently hosted and managed on Hostinger per a guy moving it 
  - (no founder reply)
- 2026-11-18 **Pre-purchase questions: password protection and paid HTML applications** Hi Team HTMLPUB I hope you are doing well. I am considering purchasing your AppSumo lifetime deal to host commercial HTML/JavaScript applications and sell online access to customers. Could you please clarify: Is password protection included in all Ap
  - (no founder reply)
- 2026-11-13 **Checkout on published pages for Brazilian buyers who pay by Pix?** Publishing a page straight from Claude or ChatGPT over MCP, with checkout and forms already on it, removes the hosting step for anyone selling a single offer. In Brazil a large share of those buyers pay by Pix rather than by card. Does the checkout r
  - (no founder reply)
- 2026-11-07 **Can We Stack Multiple Tier 2 plans and have those limits?** It would be really better if you can increase the number of pages included in the Tier 2 atleast. Also can we stack multiple Tier 2 licenses to increase pages and custom domains under same account instead of creating multiple accounts
  - founder: Thanks for asking. Licenses can't be stacked: each workspace holds one AppSumo license, so a second Tier 2 code won't add pages or domains to the same account. If you need more than Tier 2 includes, our regular plans at htmlpub.com/pricing go higher. We've shared your feedback on page limits with the team.
- 2026-11-06 **Interaction with Website Host?** My site is managed by a Tax-Specifc Website host (GetNetSet). Would I still be able to use CNAME/TEXT entries to build landing pages that would not interfere with that?
  - founder: Yes. Connect a subdomain such as pages.yourdomain.com. It uses one CNAME record and one TXT record, and your main site on GetNetSet stays exactly as it is. You'll need access to your DNS settings. If GetNetSet manages your DNS for you, ask them to add the two records. Avoid connecting your root domain (yourdomain.com), because that would point your

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 1 | |
| Real limits | 10 | 4 | |
| Vendor health | 10 | 1 | |
| Passive fit | 15 |  | |
| Bots that would use it | 5 |  | |
| Side-hustle angle | 5 |  | |
| Price/budget fit | 10 | 3 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py html-pub` then `python3 qa_scan.py html-pub`._
