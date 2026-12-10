# Buzzmark  
https://appsumo.com/products/buzzmark/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-10T12:10:42-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: License Tier 1 at $99.0 (Plus price on listing: $89.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 1; buyers 0
- Vendor founded: 2026-02-23; dates {'start_date': '2026-11-23T14:04:04.588587-06:00', 'end_date': None, 'schema_end_date': '2027-12-10T11:10:41.384379-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **License Tier 1** $99.0 (Lifetime Deal): Brands: 1; Social accounts: 3; AI posts a month: 40; AI images a month: 10; Scout runs a month: 1; Hive checks a month: 120; Team seats: 1; Roles and approvals: No; Posts you write: Unlimited; Platforms: 9; X credits a month: 500
- **License Tier 2** $199.0 (Lifetime Deal): Brands: 3; Social accounts: 9; AI posts a month: 120; AI images a month: 30; Scout runs a month: 4; Hive checks a month: 360; Team seats: 3; Roles and approvals: Yes; Posts you write: Unlimited; Platforms: 9; X credits a month: 1,250
- **License Tier 3** $399.0 (Lifetime Deal): Brands: 8; Social accounts: 18; AI posts a month: 300; AI images a month: 75; Scout runs a month: 10; Hive checks a month: 900; Team seats: 10; Roles and approvals: Yes; Posts you write: Unlimited; Platforms: 9; X credits a month: 2,500

### Pre-fill: overlap and gap
- AppSumo subcategory `social-media-management` -> capability pool `social_posting` (capability-pools.md section 5)
- Owned tools in that pool (capabilities.csv): Followr [High] Code-based x10 -> 10 Codes; Followr Studio [High] License Tier 3 x1; QuickReel [High] License Tier 4 x1; brainer.ceo [Med] Tier 4 (Growth) x1

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/mcp/make but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 1/11 entry-tier items are No/0. Key: Brands: 1; Social accounts: 3; AI posts a month: 40; AI images a month: 10
- Vendor health: **0** - 0 reviews; founded 2026-02
- Price/budget fit: **2** - Entry $99 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Which platforms can I post to?** Instagram, LinkedIn, Facebook, X, Threads, TikTok, Google Business, Bluesky and Pinterest, with Reddit and YouTube on the roadmap. Posting to X is included: every tier has a monthly X allowance that covers normal posting, and an X pack adds more if you ever need it.
- **Does it work with Claude, ChatGPT or Cursor?** Yes. Connect Buzzmark as an MCP app to plan, write and schedule from the chat, or use the command line tool and the REST API from code.
- **Will Buzz post anything without me?** Never without your go-ahead. Drafts, including the week Buzz plans for you, wait until you schedule, post or approve them. Recycle and auto-repost run only on posts you switch them on for.
- **What happens if a post fails?** You know right away: it's flagged on your Home page and an email tells you what happened. Retry or reschedule it from the post. If a platform is down for everyone, Buzzmark sends those posts again by itself once it's back.
- **How do I connect my social accounts safely?** You sign in on each platform's own page, so Buzzmark never sees your password. Bluesky connects with an app password, a separate key you can revoke in Bluesky, which we pass on to connect the account and never store. Disconnect any account in Channels whenever you like.
- **How is my data protected?** Your data is stored in the EU and encrypted in transit and at rest. Turn on two-step sign-in, and export your data or delete your account from Settings. Our AI providers don't train on your content.

### Top Q&A
- 2026-12-05 **Can Buzzmark keep Brazilian Portuguese phrasing consistent across channels?** I like that a brand can keep its voice when adapting a post for different channels. If I give Buzzmark examples in Brazilian Portuguese, will it keep the phrasing I use with customers when it rewrites a post for LinkedIn and Instagram?
  - founder: yes, it can 🇧🇷 each brand has a Hive profile: its voice. set the language to Portuguese & Buzz writes every post in Portuguese, never falling back to English the Brazilian part comes from your examples. paste at least 3 real posts into "Posts that sound right" on the Hive page. Buzz learns from up to 6 reference posts per platform, & if a phrase sh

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
| Price/budget fit | 10 | 2 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py buzzmark` then `python3 qa_scan.py buzzmark`._
