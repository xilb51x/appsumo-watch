# NextCRM  
https://appsumo.com/products/nextcrm/

**Why in this batch:** end date None -> 2026-12-30T18:00:00Z  
**Fetched:** 2026-12-18T06:32:01-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Starter (Lifetime) at $59.0 (Plus price on listing: $53.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: 5.00 from 2 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 2}; questions 5; buyers 15
- Vendor founded: 2020-01-01; dates {'start_date': '2026-11-16T08:00:02-06:00', 'end_date': '2026-12-30T12:00:00-06:00', 'schema_end_date': None, 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Starter (Lifetime)** $59.0 (Lifetime Deal): Site license: 1; Contacts: 10k; Pre-made Email Templates: 40+
- **Plus (Lifetime)** $119.0 (Lifetime Deal): Site license: 5; Contacts: 20k; Pre-made Email Templates: 100+
- **Business (Lifetime)** $199.0 (Lifetime Deal): Site license: 50; Contacts: Unlimited; Pre-made Email Templates: Unlimited

### Pre-fill: overlap and gap
- AppSumo subcategory `email-marketing` -> capability pool `email_sending` (capability-pools.md section 6)
- Owned tools in that pool (capabilities.csv): SendFox [High] License Tier 1 x1; SendFox Tier 1 - Plus Exclusive x1

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/webhook/make but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/3 entry-tier items are No/0. Key: Site license: 1; Contacts: 10k; Pre-made Email Templates: 40+
- Vendor health: **2** - 2 reviews, 5.00 avg; founded 2020-01
- Price/budget fit: **3** - Entry $59 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What is NextCRM and who is it for?** NextCRM is a WordPress email marketing and CRM plugin for small businesses and WooCommerce store owners who want contacts, campaigns, and automations managed inside WordPress.
- **Do I need an external SMTP or email service?** No, email sending is built in, so you do not need a separate SMTP plugin.
- **Can I track opens and clicks?** Yes, NextCRM shows opens, clicks, and engagement trends so you can see how subscribers interact with your emails.
- **Is NextCRM self-hosted and GDPR-friendly?** Yes, your data stays on your own WordPress site, which supports full data ownership and GDPR-aligned email marketing.
- **Can I migrate my existing contacts and email data?** Yes, you can move existing contacts and email data into NextCRM without disrupting your current setup, and the team offers migration support.
- **Does NextCRM work with WooCommerce?** Yes, NextCRM uses WooCommerce activity for segmentation and automations like abandoned cart follow-ups.

### Top Q&A
- 2026-12-16 **FluentCart?** Hi! Would you guys consider to integrate with FluentCart? I know it's your competitor's product, but it would be good for those looking to escape the bloat and baggage of Woocommerce. Looking at a FluentCart conversion for a client, they handle bundl
  - founder: Hey! Thanks for the thoughtful suggestions. We're certainly open to considering FluentCart integration. Being a competitor's product shouldn't prevent us from building integrations that benefit our users. Our priority is giving customers the flexibility to choose the tools that work best for their businesses. Regarding NextCRM vs. FluentCRM, you've
- 2026-11-26 **Is WhatsApp planned as a campaign channel next to SMS, for WooCommerce stores in Brazil?** Having CRM, SMTP, SMS and popups inside WordPress saves a small store from stacking three or four plugins. Many Brazilian WooCommerce stores reach customers on WhatsApp far more than by SMS, and their emails need accents (ç, ã, é) to show cleanly in 
  - founder: Hey! Thanks for highlighting this. We completely understand how important WhatsApp is for businesses in Brazil. The good news is that WhatsApp marketing is already available in NextCRM, including WhatsApp automation! We're also actively working on taking these capabilities to the next level as part of OmniReach. Our vision is to help businesses con
- 2026-11-27 **Do you handle everything? Or i must bring my domain/mailbox/SMTP relay and plug in into Next CRM?** Do you handle everything? Or i must bring my domain/mailbox/SMTP relay and plug in into Next CRM?
  - founder: Hey andraosemran! Great question. 😊 NextCRM is a self-hosted email marketing and CRM solution. You'll need to bring your own domain and email sending provider, such as Amazon SES or another supported SMTP service. However, NextCRM comes with built-in SMTP configuration, so you don't need to install or purchase a separate SMTP plugin. You can also c
- 2026-11-25 **Have few questions before making the purchase** 1. Is nextCRM a plugin that installed in my wordpress site? 2. If yes for question 1, then what's the requirements for the server. 3. Does NextCRM support fortune wheel in Form>?
  - founder: Hey edwa1d! Thanks for your interest in NextCRM. Happy to answer your questions. 😊 Yes! NextCRM is a self-hosted WordPress plugin. You can install it directly on your WordPress website and maintain full control over your customer data and marketing activities. NextCRM works on standard WordPress hosting. You don't necessarily need a dedicated serve
- 2026-11-18 **Roadmap and AI Plans** NextCRM has caught my attention as I plan to move a site or two back over to Wordpress. I couldn't find a public roadmap, do you have one? Alot of new CRM's are AI centric, what AI oriented features or enhancements do you intend on adding, if any?
  - founder: Hey! Thanks for your interest in NextCRM. Yes, we have a public roadmap and changelog where you can follow our planned features and latest improvements: Roadmap: https://getnextcrm.com/roadmaps/ Changelog: https://docs.getnextcrm.com/release-notes/ AI is definitely part of our vision. We've already introduced MCP integration, allowing users to conn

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

_Next: read full Q&A with `python3 qa_fetch.py nextcrm` then `python3 qa_scan.py nextcrm`._
