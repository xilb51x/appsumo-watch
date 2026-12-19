# AnyOAuth  
https://appsumo.com/products/anyoauth/

**Why in this batch:** RADAR (labs); rating 4 -> 4.5  
**Fetched:** 2026-12-19T06:31:56-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: 4.50 from 2 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 1, '5': 1}; questions 4; buyers 35
- Vendor founded: 2026-03-24; dates {'start_date': '2026-11-29T10:09:24.421758-06:00', 'end_date': None, 'schema_end_date': '2027-12-19T05:31:55.658705-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $49.0 (Lifetime Deal): Logins / month: 50,000; Applications: Unlimited; Sign-in providers: Google, GitHub; Passwordless email: No
- **2 Codes** $98.0 (Lifetime Deal): Logins / month: 150,000; Applications: Unlimited; Sign-in providers: Google, GitHub + email; Passwordless email: Yes
- **3 Codes** $147.0 (Lifetime Deal): Logins / month: 500,000; Applications: Unlimited; Sign-in providers: Google, GitHub + email; Passwordless email: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `apis-integrations` -> capability pool `automation_glue` (capability-pools.md section 20)
- Owned tools in that pool (capabilities.csv): Activepieces [Med] License Tier 3 x1; ZeroWork [Med (High once hosted)] License Tier 3 x1; Twidget.io [Med] Business Plan (Code-based x3 -> 3 Codes); Toone [unrated] Toone Pro lifetime; AnyOAuth [unrated] Agency lifetime (3 codes)
- **Name matches an owned tool:** AnyOAuth -> likely ALREADY OWNED or an upgrade

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/mcp but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 1/4 entry-tier items are No/0. Key: Logins / month: 50,000; Applications: Unlimited; Sign-in providers: Google, GitHub; Passwordless email: No
- Vendor health: **0** - 2 reviews, 4.50 avg; founded 2026-03
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Do I need a new account for every app?** No. One AnyOAuth account covers unlimited apps. Your agent creates or reuses a project for each app, registers the callback, and keeps the client secret on the backend.
- **Do I need to register callback URLs or provider apps?** No. Your agent reads the app, determines the exact callback, registers it with AnyOAuth, and writes the matching backend route. AnyOAuth manages the Google and GitHub applications.
- **Can my coding agent do the whole integration?** Yes. Install the AnyOAuth skill and MCP server, then ask your agent to create AnyOAuth login for your app. It can inspect the project, create the AnyOAuth project, implement the login, store the secret, and run checks.
- **Do I need a provider token?** No. The managed flow retrieves a verified profile through your backend. Provider tokens are not returned or stored.
- **Does AnyOAuth manage my application sessions?** The managed SDK router can create and validate encrypted application cookies for you. You can also connect your existing session store. Your application owns user records and permissions.
- **What profile information is available?** Subject, provider, provider subject, name, username, email, email verification status, and avatar. Fields that a provider does not supply are returned as null.

### Top Q&A
- 2026-11-29 **q** Will lifetime deal customers receive all future OAuth providers, including Apple, Microsoft, Facebook, Discord, LinkedIn, GitLab, Slack and Twitch, at no additional cost? Will these be available across all three lifetime tiers, or restricted to highe
  - founder: Sorry no — future providers are not included in any lifetime tier. The lifetime tiers are fixed at Google, GitHub and passwordless email: Solo is Google + GitHub, Studio and Agency add passwordless email. Apple, Microsoft, Facebook, Discord, LinkedIn, GitLab, Slack and Twitch aren't available on any plan today, and when providers like these ship th
- 2026-12-07 **A few questions from an iPhone app** Hi, I'm planning to use AnyOAuth for sign-in on my iPhone app, and I've run into a few things on mobile: - Email login. The magic link has to be opened in the same browser that started the login. On iPhone, Mail opens links in Safari or Chrome, not i
  - founder: Hi chaaarles — all three are fair, and you found the real mobile gap. 1. Email login The sign-in cookie is persistent, not session-only: HttpOnly/Secure/SameSite=Lax with Max-Age=600, so it lasts the 10-minute login window. The dashboard session is 7 days. But persistence is not the blocker on iPhone. Mail opens the link in Safari, and ASWebAuthent
- 2026-12-01 **Are token renewal counted as "login" ? because a user can stay more than 15min.** 
  - founder: Hello, The token lifetime is 15 minutes on our side. After the user logins that is how long your app can fetch their profile with the token we give you. From then on you keep the session privately on your side and choose when the user should re-login on our side. You can keep it for 1hr or a month - that's your choice. We only count each new login 
- 2026-11-29 **Does this LTD include Magic Email Link ?** 
  - founder: Yes. A magic link is included - passwordless.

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

_Next: read full Q&A with `python3 qa_fetch.py anyoauth` then `python3 qa_scan.py anyoauth`._
