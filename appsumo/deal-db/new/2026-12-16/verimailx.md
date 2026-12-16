# VeriMailX  
https://appsumo.com/products/verimailx/

**Why in this batch:** RADAR (labs); rating 5 -> 4.5  
**Fetched:** 2026-12-16T06:31:36-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 5
- Rating: 4.50 from 2 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 1, '5': 1}; questions 3; buyers 35
- Vendor founded: 2025-11-12; dates {'start_date': '2026-12-02T20:02:57.494391-06:00', 'end_date': None, 'schema_end_date': '2027-12-16T04:55:47.192660-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $49.0 (Lifetime Deal): Monthly credits: 10,000; Email finder: 1,000; Webhooks & integrations: No; Auto revalidation: No; Team seats & audit logs: No; Support level: Email support
- **2 Codes** $98.0 (Lifetime Deal): Monthly credits: 30,000; Email finder: 3,000; Webhooks & integrations: Yes; Auto revalidation: Yes; Team seats & audit logs: No; Support level: Priority support
- **3 Codes** $147.0 (Lifetime Deal): Monthly credits: 80,000; Email finder: 8,000; Webhooks & integrations: Yes; Auto revalidation: Yes; Team seats & audit logs: Yes; Support level: Priority support
- **4 Codes** $196.0 (Lifetime Deal): Monthly credits: 120,000; Email finder: 12,000; Webhooks & integrations: Yes; Auto revalidation: Yes; Team seats & audit logs: Yes; Support level: Priority support & onboarding
- **5 Codes** $245.0 (Lifetime Deal): Monthly credits: 200,000; Email finder: 20,000; Webhooks & integrations: Yes; Auto revalidation: Yes; Team seats & audit logs: Yes; Support level: Priority support & onboarding

### Pre-fill: overlap and gap
- AppSumo subcategory `cold-email` -> capability pool `email_sending` (capability-pools.md section 6)
- Owned tools in that pool (capabilities.csv): SendFox [High] License Tier 1 x1; SendFox Tier 1 - Plus Exclusive x1

### Auto-scores (0-5)
- API/webhook/MCP in tier: **1** - Entry tier says: Webhooks & integrations: No
- Real limits: **3** - 3/6 entry-tier items are No/0. Key: Monthly credits: 10,000; Email finder: 1,000; Webhooks & integrations: No; Auto revalidation: No
- Vendor health: **0** - 2 reviews, 4.50 avg; founded 2025-11
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What is a catch-all (accept-all) domain and how do you verify it?** A catch-all domain accepts every address at the SMTP layer, so ordinary verifiers can't tell a real mailbox from a fake one and return 'unknown' or 'risky'. VeriMailX runs a live check against the receiving server and resolves the individual mailbox to a definitive valid or invalid, without sending 
- **How is this different from ZeroBounce, NeverBounce or MillionVerifier?** Those tools give up on catch-all and accept-all domains and hand you back 'unknown' or 'risky'. VeriMailX keeps going past that point and resolves the mailbox to a real verdict across Microsoft 365, Google Workspace and self-hosted mail.
- **Are catch-all email addresses safe to send to?** Not automatically. Since a catch-all domain says yes to everything, sending blind risks bounces and reputation damage. VeriMailX resolves the mailbox first so you only send to addresses confirmed to exist.
- **What do the verdicts mean: valid, invalid, risky?** Valid and invalid are definitive verdicts, including on catch-all domains. 'Risky' is reserved for genuinely ambiguous signals; VeriMailX never marks a real, deliverable address as invalid.
- **Do you send an email to the recipient to check the address?** No. All checks, including catch-all resolution, are done live via SMTP-level verification without ever sending an email to the recipient.
- **Do credits expire?** No, pay-as-you-go credits never expire. Subscription plans renew monthly credits at a lower per-verification rate.

### Top Q&A
- 2026-12-14 **VeriMailX Ownership and Long-Term LTD Sustainability** Hi, I'm interested in purchasing multiple codes for the email finder and verification APIs. However, I noticed VeriMailX was recently listed for sale on SideProjectors. Has ownership changed, and what assurances can you provide regarding continued de
  - founder: Hi, thanks for asking this directly. It's a fair question before buying a lifetime deal. Ownership has not changed. I'm Indrajit, the founder, and I still own and run VeriMailX. Yes, I listed VeriMailX on SideProjectors in August. At that time we didn't have our catch-all verification yet, and growth was slow. Since then, things have changed comple
- 2026-12-14 **How does things work?** Hey Indrajit, We currently use TryKitt for catch-all email verification. I'm thinking of buying 2 or 3 codes. A few questions: 1. What's the API rate limit? How many requests can I make per second or minute? 2. How quickly do I normally get a catch-a
  - founder: Hi Akshat, Thanks for the detailed questions. Here are the answers: 1. API rate limit There's no per-second or per-minute rate limit on the API. The only cap is your monthly credit quota. In the dashboard you can run up to 3 bulk CSV/XLSX jobs at the same time. Through the API, bulk jobs run one at a time per account. 2. Speed and a single request 
- 2026-12-04 **Speciality of this product?** I have seen so many products on appsumo that offer email validation. Many have shown good results and some haven't. What is so special about your product? Can we upgrade or downgrade from any tier? Please let us know. Warm Regards
  - founder: Hi Sadashiv, thanks for asking, and you're right: there are a lot of email verifiers on AppSumo. What makes VeriMailX different: we resolve catch-all emails instead of just flagging them. Most verifiers, including the ones listed here, return "catch-all", "risky" or "unknown" for addresses on accept-all domains. In B2B, that's often 30–40% of a lis

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 1 | |
| Real limits | 10 | 3 | |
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

_Next: read full Q&A with `python3 qa_fetch.py verimailx` then `python3 qa_scan.py verimailx`._
