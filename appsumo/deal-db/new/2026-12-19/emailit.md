# Emailit  
https://appsumo.com/products/emailit/

**Why in this batch:** end date None -> 2027-01-21T05:59:59Z  
**Fetched:** 2026-12-19T06:32:10-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: License Tier 1 at $64.0 (Plus price on listing: $57.6)
- Refund window: 60 days; redeem within: 60 days; max stack: 6
- Rating: 4.18 from 225 reviews; distribution {'1': 31, '2': 12, '3': 7, '4': 10, '5': 165}; questions 893; buyers 5463
- Vendor founded: 2015-04-21; dates {'start_date': '2026-12-04T12:01:10-06:00', 'end_date': '2027-01-20T23:59:59-06:00', 'schema_end_date': None, 'timer_reason': None, 'timer_end_date': None}; ending soon: False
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
- Vendor health: **3** - 225 reviews, 4.18 avg; founded 2015-04
- Price/budget fit: **2** - Entry $64 vs ~$100 November discretionary (no business tool budget); refund 60 days

> AppSumo review summary: Customers appreciate Emailit, praising its seamless setup for transactional emails, reliable email delivery, and outstanding customer support. The founders have actively addressed feedback, enhancing documentation and adding new guides for setup. While there may still be occasional delivery issues during peak times, these are being monitored and improved. Weighing the raves against the occasional grumbles, Emailit is hitting the mark and is a solid buy for those in need of effective email solutions. With a 60-day money-back guarantee, it's worth giving it a try!

### FAQ (first 6)
- **What are the key features of Emailit?** Emailit offers a simple, no-subscription-based API for sending transactional and marketing emails. Key features include SMTP and REST API integration, SPF & DKIM verification, automatic suppression lists, detailed analytics, and webhook support.
- **How do I authenticate API requests in Emailit?** Emailit uses Bearer authentication for API requests. You need to generate an API key in your workspace credentials and include it in the Authorization header of your HTTP requests.
- **How can I set up a sending domain in Emailit?** To set up a sending domain, create a new sending domain in Emailit and add the provided SPF and DKIM DNS records to your domain's DNS settings. After adding the records, verify them in the Emailit dashboard.
- **Does Emailit support SMTP for sending emails?** Yes, Emailit supports sending emails via SMTP. You need to create a credential with SMTP type and use the provided SMTP configuration details, including host, port, encryption, username, and password.
- **How can I manage audiences programmatically in Emailit?** Emailit provides API endpoints to manage audiences, allowing you to list, create, update, and delete audiences. You can also subscribe email addresses to an audience using the API.
- **What should I do if I encounter an error with the Emailit API?** If you encounter an error, check the status code and error message returned by the API. Emailit provides documentation on different types of errors and their meanings to help you debug issues.

### Top Q&A
- 2026-12-15 **Domains & Mailboxes** How many domains I can connect & how many mailboxes can I create?
  - founder: Hi there, Domains are based on the Tier you choose (as shown in the deal terms table), and we do not provide email inboxes; we are an email sending platform, not an email inbox provider.
- 2026-12-12 **Data Retention add-on: what are the default retention periods for AppSumo licenses without it?** Hi! We're an NGO planning to use Emailit only for transactional email from our CRM, and we're trying to understand the Data Retention add-on (+$149 on the deal page). We found conflicting info. Earlier Q&A answers say that without the add-on, logs, e
  - founder: Hi there, AppSumo is based on our Pay-as-you-go. 1/ So all those questions are answered on our pricing page table : https://emailit.com/pricing/ 2/ Yes 3/ Analytics are not in retention periods, rest is as based on the pricing page 4/ Yes, you can set shorter period
- 2026-12-12 **Bulk email verification on AppSumo licenses: CSV upload, credit cost and free credits?** We'd like to clean before importing it into our CRM. From the deal page and your pricing page we understand that: • You can upload a CSV or Excel file and get a report flagging invalid, disposable and risky addresses • Verification costs 5 credits pe
  - founder: Hi there, 1/ correct 2/ any 3/ based on score and result, e.g. 20 score, risk high 4/ if you do a list, yes
- 2026-12-12 **Do any AppSumo tiers include Pro features like DMARC reports, bulk sending or the white-labeled unsubscribe page?** Hi! We're an NGO looking at Emailit to send email from our CRM. The deal terms say it follows the Pay-As-You-Go plan, which leaves out several Pro features we'd really like: • Bulk and batch sending • Delivery dashboard and advanced analytics • DMARC
  - founder: Hi there, 1/ no, the AppSumo plan is based on Pay-as-you-go plan 2/ yes, you can just subscribe to Pro and the AppSumo plan will stack on top of it 3/ no, only Pro and Business plans to opt-in
- 2026-12-08 **Do campaigns share the 2 emails/second limit with API sends?** Hi! A few questions about the sending limits: 1. Do campaign sends count against the same 2 emails/second workspace limit as API sends, or do campaigns have their own pacing? 2. If they share it, will API sends (password resets, verification codes) g
  - founder: Hi there, 1-2/ No, just the daily limit. 3/ It is not related to your plan, you can always request an increase (once a week), and it is based on your sending history. Reviewed usually <24 business hours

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
