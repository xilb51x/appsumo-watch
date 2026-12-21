# SuperMailOS  
https://appsumo.com/products/supermailos/

**Why in this batch:** RADAR (labs); rating None -> 5  
**Fetched:** 2026-12-21T06:32:12-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Pro — Lifetime at $99.0 (Plus price on listing: $89.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 2
- Rating: 5.00 from 1 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 1}; questions 7; buyers 11
- Vendor founded: 2026-08-01; dates {'start_date': '2026-12-16T11:21:07.769736-06:00', 'end_date': None, 'schema_end_date': '2027-12-21T05:32:12.266091-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Pro — Lifetime** $99.0 (Lifetime Deal): Mailboxes: 1 included; Extra mailboxes: $4/mo each; Custom domains: 3 domains; Storage per mailbox: 10 GB
- **Business — Lifetime** $199.0 (Lifetime Deal): Mailboxes: 1 included; Extra mailboxes: $4/mo each; Custom domains: Unlimited; Storage per mailbox: 30 GB

### Pre-fill: overlap and gap
- AppSumo subcategory `email-inbox-management` -> capability pool `email_aliases` (capability-pools.md section 7)
- Owned tools in that pool (capabilities.csv): ProxiedMail [Med] Code-based x1 -> Plus Plan; Shroud.email [Med] Code-based x1; Mutant Mail [Low] Code-based x2; Paced Email [Low] Code-based x1 -> Single

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/mcp/webhook but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/4 entry-tier items are No/0. Key: Mailboxes: 1 included; Extra mailboxes: $4/mo each; Custom domains: 3 domains; Storage per mailbox: 10 GB
- Vendor health: **0** - 1 reviews, 5.00 avg; founded 2026-08
- Price/budget fit: **2** - Entry $99 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Do I have to transfer my domain?** No. Your domain stays with your current registrar. On Cloudflare, DigitalOcean, Linode, Vultr and Spaceship, SuperMailOS can add the four mail records (MX, SPF, DKIM and DMARC) for you in one click. Anywhere else, the app shows exactly what to paste and checks each record live. A domain can't send u
- **Can I keep using Apple Mail, Outlook, or Thunderbird?** Yes. Every mailbox works over IMAP and SMTP. First create an app password in SuperMailOS under Settings > Phone & mail apps (a workspace owner or admin does this, and it's shown once). Then, in your mail app, choose Other or IMAP and enter: incoming IMAP mail.supermailos.com, port 993, SSL/TLS; outg
- **What is the difference between a mailbox and an alias?** A mailbox stores mail for a person or team. An alias is another address, such as billing@ or hello@, that routes mail into a mailbox. SuperMailOS includes unlimited aliases, so you can organize business addresses without paying for each alias.
- **How is SuperMailOS different from Google Workspace?** Google Workspace is an office suite (Gmail, Docs, Drive, Meet) priced per user: Business Starter is $7 a user a month on Google's annual plan (US price, Dec 2026), or $84 a year. One person can run several domains in one Workspace account with up to 30 aliases, so one person with 3 domains pays $84 
- **Can my app or AI assistant connect to SuperMailOS?** Yes. The MCP server is live. Claude, ChatGPT, Gemini and Grok connect by signing in, with no key to copy. Each assistant has its own rules: for example, full ChatGPT support needs a Business, Enterprise or Edu plan, and Gemini's custom apps are for personal Google accounts in the US. Claude Code, Co
- **Are there iPhone and Android apps?** Yes. SuperMailOS is on the App Store (iPhone, iOS 18 or later) and Google Play. Sign in with your account, or scan the code shown in the web app. You can also use the web inbox, or any mail app over IMAP and SMTP.

### Top Q&A
- 2026-12-20 **Since we can purchase multiple codes and redeem under different accounts. Why not allow stacking under one account?** 
  - founder: Hi! This deal uses AppSumo's tier setup: no codes and no stacking, you just pick the tier that fits. Each license is its own workspace, so a second purchase gives you a second, separate account rather than more room in the first one. If you need more in one account, here's what works: Business (Tier 2) gives you unlimited domains and 30 GB in the s
- 2026-12-20 **My Only...** I purchased this and so far, love it and hope any future updates will be thrilling but my only fear is if SuperMailOS went out of business with them my business would take a serious hit. Do you have any strategy for scenarios where things go wrong?
  - founder: Hi! Thanks, glad you're enjoying it, and it's a fair question to ask. This lifetime deal is a limited launch offer for a small group of early customers. It helps us reach more people, but our main business is our regular monthly plans, and we've planned for the long term. You're also never locked in. Your domain stays yours (no transfer, your DNS s
- 2026-12-20 **is email hosting of @mycompany.com also included in the deal?** 
  - founder: Hi! Yes, that's exactly what the deal is: email on your own domain, so you@mycompany.com, plus hello@, support@ or any other address on it, for life. Pro covers 3 domains and Business unlimited. Both come with 1 mailbox (one login and inbox, 10 GB on Pro, 30 GB on Business), unlimited free aliases and IMAP/SMTP for any mail app. Extra mailboxes are
- 2026-12-18 **Templates** Hello, do you have the possibility of using html templates so you can answer people with it and modify it as needed. Can an email account/address have its own signature in html? Please let me know
  - founder: Hi! Honest answers to both: Templates: not yet. The SuperMailOS web app doesn't have saved reply templates today. If you use a mail app with your mailbox over IMAP/SMTP (Outlook, Apple Mail, Thunderbird), its own templates work fine. Signatures: every mailbox has its own signature (Settings, then Signature & name), and it switches automatically whe
- 2026-12-18 **Amazon ses for transactional emails** Hi Do you support Amazon ses for transactional emails ? Can I connect and configure my own ? Thanks
  - founder: Hi Kris! You can't use your own Amazon SES as SuperMailOS's sending route. We run our own mail servers to sign and verify outgoing emails. But SES and SuperMailOS work perfectly fine on the same domain. I'd recommend: - SES: Transactional emails from your app (OTPs, receipts, password resets). - SuperMailOS: Your inboxes (hello@, support@) and repl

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

_Next: read full Q&A with `python3 qa_fetch.py supermailos` then `python3 qa_scan.py supermailos`._
