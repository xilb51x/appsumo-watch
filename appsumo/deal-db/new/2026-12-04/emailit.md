# Emailit  
https://appsumo.com/products/emailit/

**Why in this batch:** end date 2026-12-04T18:00:00Z -> None  
**Fetched:** 2026-12-04T14:50:31-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: License Tier 1 at $64.0 (Plus price on listing: $57.6)
- Refund window: 60 days; redeem within: 60 days; max stack: 6
- Rating: 4.20 from 224 reviews; distribution {'1': 30, '2': 12, '3': 7, '4': 10, '5': 165}; questions 887; buyers 5424
- Vendor founded: 2015-04-21; dates {'start_date': '2026-12-04T12:01:10-06:00', 'end_date': None, 'schema_end_date': '2027-12-04T13:47:10.825110-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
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
- Vendor health: **3** - 224 reviews, 4.20 avg; founded 2015-04
- Price/budget fit: **2** - Entry $64 vs ~$100 November discretionary (no business tool budget); refund 60 days

> AppSumo review summary: Customers appreciate Emailit, praising its reliable email delivery, user-friendly interface, and outstanding customer support. There are a few hiccups like limited documentation and some initial rate limits, but these are just small bumps on the road. Weighing the raves against the occasional grumbles, Emailit is hitting the mark and is a solid buy for those in need of an efficient email solution. With a fair pay-as-you-go pricing model and no subscriptions, it's worth giving it a try—this deal is a steal at less than $1 per 10,000 emails!

### FAQ (first 6)
- **What are the key features of Emailit?** Emailit offers a simple, no-subscription-based API for sending transactional and marketing emails. Key features include SMTP and REST API integration, SPF & DKIM verification, automatic suppression lists, detailed analytics, and webhook support.
- **How do I authenticate API requests in Emailit?** Emailit uses Bearer authentication for API requests. You need to generate an API key in your workspace credentials and include it in the Authorization header of your HTTP requests.
- **How can I set up a sending domain in Emailit?** To set up a sending domain, create a new sending domain in Emailit and add the provided SPF and DKIM DNS records to your domain's DNS settings. After adding the records, verify them in the Emailit dashboard.
- **Does Emailit support SMTP for sending emails?** Yes, Emailit supports sending emails via SMTP. You need to create a credential with SMTP type and use the provided SMTP configuration details, including host, port, encryption, username, and password.
- **How can I manage audiences programmatically in Emailit?** Emailit provides API endpoints to manage audiences, allowing you to list, create, update, and delete audiences. You can also subscribe email addresses to an audience using the API.
- **What should I do if I encounter an error with the Emailit API?** If you encounter an error, check the status code and error message returned by the API. Emailit provides documentation on different types of errors and their meanings to help you debug issues.

### Top Q&A
- 2026-12-02 **What about new features for us?** Sumolings don’t like special plans. They always end up having limited functionality :☹️ It’s a shame that we’re stuck on a special plan and don’t at least have parity with the Pro or Business plans. We don’t have access to new features: ▪️Commerce ▪️
  - founder: Hi Jack, As mentioned in our Product updates, we added and improved over 1000 features within 2026. Most of them are available on Pay-as-you-go plan, as well as the AppSumo LTD that is based on it. The features you mentioned are all more advanced, which require more resources and a different pricing structure. They are designed so businesses withou
- 2026-11-27 **Any possibility to add more Pro plan features?** Love EmailIt and want more of it specifically: Delivery dashboard, Advanced Analytics and DMARC reports!
  - founder: Hi there, Most of our new features are included in Pay-as-you-go plan that the AppSumo one is based on. However, some more advanced features require different pricing structure, so for those we introduced Pro and Business plans. You can always opt-in for those even with your AppSumo license, if you need those advanced features.
- 2026-11-28 **Are new features included** Hi, I saw your reply to a customer who had purchased the Appsumo deal the last time you were here. And I believe you told them to go their Appsumo account and upgrade and they would keep the existing features, and get some new features. I purchased t
  - founder: Hi there, I believe that this was related to the sending domains limit of Tier 1-2. All AppSumo Tiers are based on our Pay-as-you-go plan, with Tier specific limits as shown in the table. We have added over 1000+ improvements and features to the plan AppSumo is based on. However, some more advanced features required different pricing model so we ad
- 2026-11-27 **Is the MJML Visual Editor and .mjml import included ?** 
  - founder: Its in Beta, but yes.
- 2026-11-26 **What is your team size and target SLA on support requests** 1. Can you share your team size and support SLA? 2. Do you have release log for features you released? 3. Do you have public roadmap of upcoming features? 4. What are different plans mapped to and why sumolings don't get free upgrades even on 3+ tier
  - founder: Hi there, 1/ Currently 6 people are engaged with Emailit project, support SLA is on our pricing page: https://emailit.com/pricing/ 2/ Sure: https://emailit.com/docs/changelog/ 3/ No public roadmap 4/ AppSumo plan is based on our Pay-as-you-go plan, and all updates to this plan are included. (We released over 1000+ platform improvements and features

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
