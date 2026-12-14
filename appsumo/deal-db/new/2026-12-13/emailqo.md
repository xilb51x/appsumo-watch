# EmailQo  
https://appsumo.com/products/emailqo/

**Why in this batch:** RADAR (labs); price $49.0 -> $59.0; Plus price $44.1 -> $53.1; tiers [['1 Code', 49.0], ['2 Codes', 98.0], ['3 Codes', 147.0]] -> [['1 Code', 59.0], ['2 Codes', 118.0], ['3 Codes', 177.0]]  
**Fetched:** 2026-12-13T21:35:11-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $59.0 (Plus price on listing: $53.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: 5.00 from 1 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 1}; questions 4; buyers 28
- Vendor founded: 2026-07-20; dates {'start_date': '2026-11-13T04:53:46.321231-06:00', 'end_date': None, 'schema_end_date': '2027-12-13T20:34:02.723209-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $59.0 (Lifetime Deal): Email accounts: 5; Contacts: 10,000; Domains: 2; Campaigns: 10; Verifications: 200/mo; A/B testing: No; Reply detection: No; Analytics: No; Client workspaces: No; Team seats: 1
- **2 Codes** $118.0 (Lifetime Deal): Email accounts: 20; Contacts: 50,000; Domains: 10; Campaigns: Unlimited; Verifications: Unlimited; A/B testing: Yes; Reply detection: Yes; Analytics: Yes; Client workspaces: No; Team seats: 3
- **3 Codes** $177.0 (Lifetime Deal): Email accounts: Unlimited; Contacts: Unlimited; Domains: Unlimited; Campaigns: Unlimited; Verifications: Unlimited; A/B testing: Yes; Reply detection: Yes; Analytics: Yes; Client workspaces: Yes; Team seats: Unlimited

### Pre-fill: overlap and gap
- AppSumo subcategory `email-inbox-management` -> capability pool `email_aliases` (capability-pools.md section 7)
- Owned tools in that pool (capabilities.csv): ProxiedMail [Med] Code-based x1 -> Plus Plan; Shroud.email [Med] Code-based x1; Mutant Mail [Low] Code-based x2; Paced Email [Low] Code-based x1 -> Single

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/webhook but the entry-tier list does not confirm it (unverified)
- Real limits: **3** - 4/10 entry-tier items are No/0. Key: Email accounts: 5; Contacts: 10,000; Domains: 2; Campaigns: 10
- Vendor health: **0** - 1 reviews, 5.00 avg; founded 2026-07
- Price/budget fit: **3** - Entry $59 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **How does the Claude and ChatGPT connector work?** Add EmailQo as a connector in Claude or ChatGPT and sign in once. Then ask for what you need: import a list, draft a campaign, check replies or sender health. Anything that would send email opens an approval page first, and nothing goes out until you approve it. You can also use EmailQo entirely wit
- **I'm not technical. Can I set this up myself?** Yes, for most people. A setup wizard walks you through connecting your email and checking your domain. One step may ask you to add a few settings at your domain registrar, and EmailQo detects where your domain is managed and shows you exactly what to copy.
- **Can I use my normal Gmail or Outlook account?** Yes. Connect Gmail, Outlook, Zoho or any account that supports SMTP. Amazon SES is optional, for higher volume at lower cost.
- **Why can't I send a full campaign on day 1?** Inbox providers distrust accounts that go from quiet to busy overnight. A new inbox starts at about 20 sends a day and ramps to its full limit over 14 days, while warmup keeps building trust in the background. It protects your domain, and it's the reason your later campaigns land.
- **Will this guarantee my emails reach the inbox?** No tool can promise that. EmailQo catches the common, fixable reasons emails land in spam before you send, and pauses a campaign automatically if bounces reach 4%.
- **Can my team or my clients use one account?** Yes. You get 1 seat with 1 code, 3 with 2 codes and unlimited with 3 codes, each person with their own login. The owner invites teammates as admins or members, and only the owner handles billing. With 3 codes you also get client workspaces, with separate senders, domains, lists and campaigns for eac

### Top Q&A
- 2026-12-07 **Follow ups.** Hi! When EmailQo sends a follow-up, does it quote the previous email below it (like a normal reply in the same thread), or is the follow-up sent on its own without the earlier message? Thanks!
  - founder: Hey! Great question. By default, follow-ups go out as a real reply in the same thread: "Re:" subject, proper In-Reply-To/References headers, and the earlier email(s) quoted below (Gmail-style, like a normal reply chain). That said, it's your choice per step. On each follow-up you can pick "Same thread" (the default, threaded and quoted) or "Separat
- 2026-11-15 **Contacts** Hi Nilesh, could you clarify how "Contacts" are counted toward the plan limits (10k / 50k)? Specifically: 1. Is the limit a monthly sending/active allowance (resetting each month) or a total storage cap in the database? 2. Does deleting old contacts 
  - founder: Hi, here's exactly how it works: 1. It's a storage cap, not a monthly allowance. We count how many contacts exist in your account right now against your plan's limit. Nothing resets monthly, there's no separate "sending" counter. 2. Yes. Delete contacts and that frees up room immediately, since we check your current count live, not a running total.
- 2026-11-15 **Do you have MCP on the roadmap?** 
  - founder: Yes, this is on our roadmap. The groundwork is already there (contacts, campaigns, personalization all run through clean APIs), so connecting Claude and ChatGPT is a real next step, not a stretch. Grab EmailQo now while the deal's live, and you'll have this the moment it ships.
- 2026-11-14 **Warmup pool** With unlimited sending accounts supported, the quality of the warmup pool is make-or-break. Can you share a bit more about your warmup infrastructure? Roughly how many inboxes are actively rotating, and is the pool mostly made up of aged Google Works
  - founder: Good question, and exactly the kind of thing worth checking before you buy. The pool is built from real connected sending accounts across our customer base, not a batch of purchased or aged throwaway inboxes. When you connect a sender for warmup, it joins the same pool other customers warm up against, and theirs joins yours. Right now that mix runs

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 2 | |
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

_Next: read full Q&A with `python3 qa_fetch.py emailqo` then `python3 qa_scan.py emailqo`._
