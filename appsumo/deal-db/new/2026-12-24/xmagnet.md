# XMagnet  
https://appsumo.com/products/xmagnet/

**Why in this batch:** rating 4.33 -> 4.67  
**Fetched:** 2026-12-24T06:32:17-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: License Tier 1 at $59.0 (Plus price on listing: $53.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 4
- Rating: 4.67 from 6 reviews; distribution {'1': 0, '2': 0, '3': 1, '4': 0, '5': 5}; questions 12; buyers 11
- Vendor founded: 2025-01-01; dates {'start_date': '2026-11-04T12:00:12.004920-06:00', 'end_date': None, 'schema_end_date': '2027-12-24T05:32:16.791329-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **License Tier 1** $59.0 (Lifetime Deal): Nextgen sends: 10,000; Nextgen domains: 5 domains; Contacts: 5,000; MyConvo mailboxes: 10; One-time credits: 100; One-time Dottie Execution Token: 250,000
- **License Tier 2** $169.0 (Lifetime Deal): Nextgen sends: 30,000; Nextgen domains: 10 domains; Contacts: 20,000; MyConvo mailboxes: 20; One-time credits: 300; One-time Dottie Execution Token: 500,000
- **License Tier 3** $299.0 (Lifetime Deal): Nextgen sends: 50,000; Nextgen domains: 50 domains; Contacts: 75,000; MyConvo mailboxes: 50; One-time credits: 500; One-time Dottie Execution Token: 1,000,000
- **License Tier 4** $549.0 (Lifetime Deal): Nextgen sends: 100,000; Nextgen domains: Unlimited; Contacts: Unlimited; MyConvo mailboxes: Unlimited; One-time credits: 1,500; One-time Dottie Execution Token: 5,000,000

### Pre-fill: overlap and gap
- AppSumo subcategory `sales-outreach` -> capability pool `lead_data` (capability-pools.md section 8)
- Owned tools in that pool (capabilities.csv): Influencify [Low] License Tier 1 x1; LeadRocks [Low] Code-based x1 -> 1 Code

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/mcp/make but the entry-tier list does not confirm it (unverified)
- Real limits: **2** - 0/6 entry-tier items are No/0. Key: Nextgen sends: 10,000; Nextgen domains: 5 domains; Contacts: 5,000; MyConvo mailboxes: 10
- Vendor health: **1** - 6 reviews, 4.67 avg; founded 2025-01
- Price/budget fit: **3** - Entry $59 vs ~$100 November discretionary (no business tool budget); refund 60 days

> AppSumo review summary: XMagnet is designed to bring prospect discovery, contact-data enrichment, email validation, and personalized campaign management into one platform. The founders say they’re refining the product based on user feedback, with clearer per-record data costs, recurring credits, and credits that don’t expire among the planned improvements. AppSumo mailbox and domain limits have also been increased across all tiers, with updated limits available to existing customers. The founders welcome feedback on workflow fit, useful features, challenges, and desired improvements or integrations. The supplied information doesn’t substantiate claims about Dottie, MCP, CRM, booked meetings, a 4.6 rating, or a 60-d

### FAQ (first 6)
- **What is XMagnet and what does it do?** XMagnet is a next-generation AI-powered email marketing and outreach platform that helps B2B teams discover and enrich contacts, verify emails, create and send personalized campaigns (MyConvo and NextGen), automate follow-ups, monitor deliverability, and measure revenue attribution from a single pla
- **What is Dottie and what can it do inside XMagnet?** Dottie is XMagnet’s built-in AI execution agent that provides product documentation and step-by-step guidance, helps troubleshoot issues and create structured bug reports, walks users through onboarding (connecting email, importing contacts, warming domains), generates exportable documentation, and 
- **How do I connect my Gmail or Outlook mailbox to XMagnet?** Within the XMagnet dashboard go to Settings → Connect Account and link your Gmail or Outlook mailbox to send MyConvo (one-to-one) campaigns directly from your own email account.
- **Does XMagnet provide a public API and how do I authenticate requests?** Yes. XMagnet provides a REST API (base https://api.xmagnet.ai/v1) for contact enrichment, email validation and credits; every request must include an API key passed in the X-API-Key header or as a Bearer token (examples in the API Reference).
- **What does XMagnet's email validation API return and what do result values mean?** The validation endpoint returns a deliverability result and score. Result values include: 'deliverable' (valid and accepting mail), 'undeliverable' (does not exist or rejects mail), 'risky' (catch-all, disposable, or role-based) and 'unknown' (unable to determine).
- **How does API caching work and how can I force a fresh lookup?** XMagnet automatically caches enrichment and validation results for 30 days; if a contact was enriched within the last 30 days the cached result is returned and no credits are consumed. To force a fresh lookup include "force_refresh": true in the request body (which will consume credits).

### Top Q&A
- 2026-12-14 **XMagnet – Database Quality, API Access & Recurring LTD Credits** Hi, I'm primarily interested in your 200M+ contact database. Can we search and export decision-makers by company, industry and job title via REST API? How frequently is your data updated, and are there any plans to include recurring monthly data cred
  - founder: Hi there, Thank you for your interest in XMagnet! Here’s some clarification: Database Search: Yes, you can discover contacts using criteria such as company, industry, job title, and other available filters. API Access: XMagnet supports API-based integrations for data-related workflows. Please reach out to our team (via the in-app book demo options 
- 2026-11-04 **Domains and mailbox numbers seem low for outreach. How much is extra cost to add more domains?** I couldn't purchase this with the number of domains. 5 mailboxes will only send out 7,500 emails per month on Tier 4. Let me know if I'm missing something. Typically you can put 4-5 mailboxes on one domain also.
  - founder: Hi Dan, Thanks for raising this. You're correct that 5 MyConvo mailboxes sending 50 emails per day each would amount to approximately 7,500 emails per month on Tier4. However, XMagnet supports two different sending approaches: 1. MyConvo – Mailbox Outreach - Tier 4 includes 5 mailboxes. - 50 emails per mailbox per day. - Designed for cold/sales out
- 2026-12-05 **Could I start with a lower-tier plan and upgrade later?** 
  - founder: Hi there, Thanks for your interest in XMagnet! Yes, you can upgrade your tier directly from the AppSumo product page. Once your license is activated, go to **View & Change Plan** and select your preferred tier. No code stacking is required. Enjoy! Thanks, DS
- 2026-11-05 **Downloading leads** Can I export lead data, and are there daily or monthly download limits? I have an existing email workflow and only need XMagnet for lead generation. Can I export leads directly to my system, and are there specific caps on the number of leads I can do
  - founder: Hi there, Yes! You can search, validate, enrich, and export company/contacts as CSV files without any daily or monthly limits. You can continue searching and downloading as long as you have sufficient credits in your XMagnet account. We do have API integration; you can connect your email system to send/receive data from XMagnet. Thanks, Deepa
- 2026-11-05 **RSS newsletters, lead sources, email privacy and reusable Brand Voice?** Please clarify: RSS: Can multiple feeds generate scheduled newsletters with images, excerpts and links? Can Dottie curate/summarise them? Leads: Which lead types, countries and sources (e.g. LakeB2B, PDL, LinkedIn) are covered? How are leads verified
  - founder: Hi Marcus, Thank you for your detailed questions! Please find my answers below. Question 1: RSS: Can multiple feeds generate scheduled newsletters with images, excerpts, and links? Can Dottie curate/summarise them? Answer: Not yet. RSS feeds aren't supported today. You can create newsletter-style campaigns (written by you or by AI) and schedule the

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 2 | |
| Real limits | 10 | 2 | |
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

_Next: read full Q&A with `python3 qa_fetch.py xmagnet` then `python3 qa_scan.py xmagnet`._
