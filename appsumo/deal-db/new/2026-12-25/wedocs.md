# weDocs  
https://appsumo.com/products/wedocs/

**Why in this batch:** now ENDING SOON  
**Fetched:** 2026-12-25T06:31:56-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: License Tier 1 at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 2
- Rating: 5.00 from 1 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 1}; questions 13; buyers 23
- Vendor founded: 2020-03-17; dates {'start_date': '2026-11-20T12:00:00-06:00', 'end_date': '2027-01-08T23:59:59-06:00', 'schema_end_date': None, 'timer_reason': {'reason': 'General access ending', 'messaging': {'extra_large': 'Deal ends in', 'large': 'Deal ends in', 'medium': 'Deal ends in', 'small': 'Deal ends in', 'info_tip': "This deal is only in our store for a limited time. Don't miss out!"}, 'sale_ends_at': None}, 'timer_end_date': None}; ending soon: True
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **License Tier 1** $49.0 (Lifetime Deal): Sites: 1
- **License Tier 2** $139.0 (Lifetime Deal): Sites: Unlimited

### Pre-fill: overlap and gap
- AppSumo subcategory `wordpress` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions mcp but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/1 entry-tier items are No/0. Key: Sites: 1
- Vendor health: **2** - 1 reviews, 5.00 avg; founded 2020-03
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What is weDocs?** weDocs is a WordPress plugin for building documentation and knowledge bases on your own site, with nested articles, public and private docs, live search, templates, and an Assistant Widget with a contact form.
- **How many sites can I use weDocs on?** License Tier 1 covers 1 site. License Tier 2 covers unlimited sites.
- **Is this really lifetime access?** Yes, your license gives you lifetime access to your tier's features, including future updates to those features.
- **Where are my docs stored?** Your docs live in your own WordPress install, so you keep full ownership of your content.
- **Is the AI chatbot included?** No, the AI chatbot is a separate add-on sold by weDocs and isn't part of this deal. Every feature listed in the plan table is included.
- **Can I export my documentation?** Yes, weDocs exports documentation in XML format, which can also be imported back into weDocs.

### Top Q&A
- 2026-12-23 **Google Docs to WeDocs** (1) Any ideas on how i can publish my articles written in Google Docs into WeDocs ? (2) I would also like to sync the changes i make in Google Docs into WeDocs along with correct formatting If not, any plans to develop such a feature ? Regards
  - founder: Hi StarSumo, Thanks for the question. 1. Publishing Google Docs articles in weDocs: There's no direct Google Docs import yet, but copy and paste works well. weDocs articles use the WordPress block editor, so when you paste from Google Docs, headings, bold/italic, lists, links and tables come in as blocks. For images, it's best to upload them to the
- 2026-11-23 **Bullet Points Question** If instead of navigation icons, we want to use bullet points on a page. How is that done?
  - founder: Hi LTDLover954, Thanks for the question. 1. Elementor "Docs Grid" widget: Set the layout to "List", then go to Style > "List View" > "List Icon" and pick a small circle icon. It shows as a bullet next to each doc title. 2. [wedocs] docs page and doc sidebar: There's no setting for this icon, but you can switch it to a bullet in Appearance > Customi
- 2026-11-23 **Data store** Hi, where are the data stored? Are they in wp_posts table, or it on custom wp table for best performance?
  - founder: Hi Zazezi, Thanks for the question. 1. Where the data is stored: weDocs uses the standard WordPress tables and does not create any custom database tables. Docs, sections and articles are saved in wp_posts as the "docs" post type. FAQs, the changelog and the glossary (Pro) are their own post types in wp_posts too. Tags and FAQ groups are in the norm
- 2026-11-16 **Can the knowledge base run in Brazilian Portuguese next to English?** Self-hosted docs, FAQs and changelogs in one WordPress plugin is handy for SaaS teams that already run their site there. Teams selling into Brazil usually keep docs in English and Portuguese side by side. Does weDocs work with WPML or Polylang, and d
  - founder: Hi realmarketlabs, Thanks for the question. Here is where weDocs stands today: 1. WPML / Polylang: weDocs has no built-in WPML or Polylang integration. Docs are a standard public WordPress post type ("docs") and search uses the normal WordPress query, so you can set WPML or Polylang to translate the "docs" post type and keep English and Portuguese 
- 2026-11-16 **Could this be used as a knowledge base for an AI agent❓** What other applications do you see when combined with AI?
  - founder: Hi Jack, 1. Could this be used as a knowledge base for an AI agent? Partly, yes. Your weDocs articles are published as normal web pages, so an AI tool that reads public pages can use them as source material. weDocs also has an AI Assistant widget that answers readers' questions from your docs and links them to the matching articles. The AI Chatbot 

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 2 | |
| Real limits | 10 | 5 | |
| Vendor health | 10 | 2 | |
| Passive fit | 15 |  | |
| Bots that would use it | 5 |  | |
| Side-hustle angle | 5 |  | |
| Price/budget fit | 10 | 3 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py wedocs` then `python3 qa_scan.py wedocs`._
