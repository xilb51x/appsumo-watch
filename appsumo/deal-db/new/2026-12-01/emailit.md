# Emailit  
https://appsumo.com/products/emailit/

**Why in this batch:** end date 2026-12-01T18:00:00Z -> 2026-12-04T18:00:00Z  
**Fetched:** 2026-12-01T14:25:26-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: License Tier 1 at $64.0 (Plus price on listing: $57.6)
- Refund window: 60 days; redeem within: 60 days; max stack: 6
- Rating: 4.19 from 222 reviews; distribution {'1': 30, '2': 12, '3': 7, '4': 9, '5': 164}; questions 886; buyers 5382
- Vendor founded: 2015-04-21; dates {'start_date': '2026-12-01T12:00:01-06:00', 'end_date': '2026-12-04T12:00:00-06:00', 'schema_end_date': None, 'timer_reason': {'reason': 'Plus access ending', 'messaging': {'extra_large': 'Plus access ends in', 'large': 'Plus access ends in', 'medium': 'Plus access ends in', 'small': 'Plus access ends in', 'info_tip': "Plus members, this is your last chance to grab this exclusive deal before it's gone!"}, 'sale_ends_at': None}, 'timer_end_date': None}; ending soon: True
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **License Tier 1** $64.0 (Lifetime Deal): Domain(s): 1; Credits per month: 20,000; One-time bonus credits: 0; Workspace member(s): 1; Forms: No
- **License Tier 2** $89.0 (Lifetime Deal): Domain(s): 2; Credits per month: 50,000; One-time bonus credits: 0; Workspace member(s): 2; Forms: No
- **License Tier 3** $229.0 (Lifetime Deal): Domain(s): Unlimited; Credits per month: 100,000; One-time bonus credits: 0; Workspace member(s): 3; Forms: Yes
- **License Tier 4** $399.0 (Lifetime Deal): Domain(s): Unlimited; Credits per month: 250,000; One-time bonus credits: 0; Workspace member(s): 4; Forms: Yes
- **License Tier 5** $529.0 (Lifetime Deal): Domain(s): Unlimited; Credits per month: 1,000,000; One-time bonus credits: 0; Workspace member(s): 5; Forms: Yes
- **License Tier 6** $829.0 (Lifetime Deal): Domain(s): Unlimited; Credits per month: 2,000,000; One-time bonus credits: 2,000,000; Workspace member(s): 6; Forms: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `email-marketing` -> capability pool `email_sending` (capability-pools.md section 6)
- Owned tools in that pool (capabilities.csv): SendFox [High] License Tier 1 x1; SendFox Tier 1 - Plus Exclusive x1

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/mcp/webhook/make but the entry-tier list does not confirm it (unverified)
- Real limits: **2** - 2/5 entry-tier items are No/0. Key: Domain(s): 1; Credits per month: 20,000; One-time bonus credits: 0; Workspace member(s): 1
- Vendor health: **3** - 222 reviews, 4.19 avg; founded 2015-04
- Price/budget fit: **2** - Entry $64 vs ~$100 November discretionary (no business tool budget); refund 60 days

> AppSumo review summary: Customers appreciate Emailit, praising its seamless setup for transactional emails, impressive deliverability rates, and outstanding customer support. The founders have actively addressed feedback, enhancing documentation and adding guides for SMTP integration. While there were initial verification delays, these have been improved. Weighing the raves against the occasional grumbles, Emailit is hitting the mark and is a solid buy for those in need of reliable email solutions. With a 60-day money-back guarantee, there's no reason not to give it a try—this deal is definitely worth it!

### FAQ (first 6)
- **What are the key features of Emailit?** Emailit offers a simple, no-subscription-based API for sending transactional and marketing emails. Key features include SMTP and REST API integration, SPF & DKIM verification, automatic suppression lists, detailed analytics, and webhook support.
- **How do I authenticate API requests in Emailit?** Emailit uses Bearer authentication for API requests. You need to generate an API key in your workspace credentials and include it in the Authorization header of your HTTP requests.
- **How can I set up a sending domain in Emailit?** To set up a sending domain, create a new sending domain in Emailit and add the provided SPF and DKIM DNS records to your domain's DNS settings. After adding the records, verify them in the Emailit dashboard.
- **Does Emailit support SMTP for sending emails?** Yes, Emailit supports sending emails via SMTP. You need to create a credential with SMTP type and use the provided SMTP configuration details, including host, port, encryption, username, and password.
- **How can I manage audiences programmatically in Emailit?** Emailit provides API endpoints to manage audiences, allowing you to list, create, update, and delete audiences. You can also subscribe email addresses to an audience using the API.
- **What should I do if I encounter an error with the Emailit API?** If you encounter an error, check the status code and error message returned by the API. Emailit provides documentation on different types of errors and their meanings to help you debug issues.

### Top Q&A
- 2026-11-27 **Any possibility to add more Pro plan features?** Love EmailIt and want more of it specifically: Delivery dashboard, Advanced Analytics and DMARC reports!
  - founder: Hi there, Most of our new features are included in Pay-as-you-go plan that the AppSumo one is based on. However, some more advanced features require different pricing structure, so for those we introduced Pro and Business plans. You can always opt-in for those even with your AppSumo license, if you need those advanced features.
- 2026-11-28 **Are new features included** Hi, I saw your reply to a customer who had purchased the Appsumo deal the last time you were here. And I believe you told them to go their Appsumo account and upgrade and they would keep the existing features, and get some new features. I purchased t
  - founder: Hi there, I believe that this was related to the sending domains limit of Tier 1-2. All AppSumo Tiers are based on our Pay-as-you-go plan, with Tier specific limits as shown in the table. We have added over 1000+ improvements and features to the plan AppSumo is based on. However, some more advanced features required different pricing model so we ad
- 2026-11-27 **Is the MJML Visual Editor and .mjml import included ?** 
  - founder: Its in Beta, but yes.
- 2026-11-26 **What is your team size and target SLA on support requests** 1. Can you share your team size and support SLA? 2. Do you have release log for features you released? 3. Do you have public roadmap of upcoming features? 4. What are different plans mapped to and why sumolings don't get free upgrades even on 3+ tier
  - founder: Hi there, 1/ Currently 6 people are engaged with Emailit project, support SLA is on our pricing page: https://emailit.com/pricing/ 2/ Sure: https://emailit.com/docs/changelog/ 3/ No public roadmap 4/ AppSumo plan is based on our Pay-as-you-go plan, and all updates to this plan are included. (We released over 1000+ platform improvements and features
- 2026-11-26 **Pay As You Go for the highest tier?** Why does it treat me like a second class person when I have the highest tier yet it shows me as Pay As You Go and I have to wait to get manual approval when I want to approve a domain. Also I am finding out that most things are now locked behind a su
  - founder: Hi thereC AppSumo plan is based on our Pay-as-you-go plan. (As it says in the deal) Since a year ago, we added manual verification requirement for newly purchased domains ( 98,5 delivery rates this whole year). And no, most of the new features are still on Pay-as-you-go. Only more advanced features that require different pricing model are in our ne

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 2 | |
| Real limits | 10 | 2 | |
| Vendor health | 10 | 3 | |
| Passive fit | 15 |  | |
| Bots that would use it | 5 |  | |
| Side-hustle angle | 5 |  | |
| Price/budget fit | 10 | 2 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py emailit` then `python3 qa_scan.py emailit`._
