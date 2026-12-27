# CompanyScribe  
https://appsumo.com/products/companyscribe/

**Why in this batch:** RADAR (labs); rating None -> 5  
**Fetched:** 2026-12-27T06:31:49-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: License Tier 1 at $39.0 (Plus price on listing: $35.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: 5.00 from 1 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 1}; questions 7; buyers 11
- Vendor founded: 2026-10-01; dates {'start_date': '2026-11-24T08:00:09.966259-06:00', 'end_date': None, 'schema_end_date': '2027-12-27T05:31:48.494644-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **License Tier 1** $39.0 (Lifetime Deal): Business workspace: 1 client workspace; Storage: 5 GB; White-label: No
- **License Tier 2** $99.0 (Lifetime Deal): Business workspace: 5 client workspaces; Storage: 25 GB; White-label: Yes
- **License Tier 3** $199.0 (Lifetime Deal): Business workspace: 15 client workspaces; Storage: 50 GB; White-label: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `remote-collaboration` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions mcp/webhook but the entry-tier list does not confirm it (unverified)
- Real limits: **4** - 1/3 entry-tier items are No/0. Key: Business workspace: 1 client workspace; Storage: 5 GB; White-label: No
- Vendor health: **0** - 1 reviews, 5.00 avg; founded 2026-10
- Price/budget fit: **3** - Entry $39 vs ~$100 November discretionary (no business tool budget); refund 60 days
- Unanswered top questions: 1

### FAQ (first 6)
- **How is this different from Trainual or Scribe?** They document your own company. CompanyScribe documents your clients: a workspace each, their approval, your brand.
- **Will my client's team use it?** No tool can promise that, but each new hire gets a starting list, and you see who finished.
- **Do I need an AI key?** Yes. You or your client connect OpenAI, Anthropic, Google or OpenRouter and pay them directly. Cost depends on the model and how much material you use.
- **What can I upload?** PDF, Word, text and Markdown files, notes and websites. Audio up to 25 MB with an OpenAI, Google or OpenRouter key. Video up to 30 minutes with a Google or OpenRouter key.
- **What exactly is white-labeled?** Your domain, login page, logo and colors, on Agency plans. Emails show the workspace name and color, but no logo, and come from our address.
- **Can my client edit guides?** Yes, if you give them edit access. Otherwise they comment and approve.

### Top Q&A
- 2026-12-26 **Is Help Avaiable** Hi, how do I ask for help in the app? I was looking for a button but did not find it. Also, in the AI settings, I see "Video" is disabled. Can you let me know if this is on purpose?
  - (no founder reply)
- 2026-12-10 **Tier 3: Shared storage, client-owned cloud storage, external RAG access, encryption and GDPR compliance?** Hi! I’m considering Tier 3 for my AI agency. 1. Is 50 GB shared across all 15 clients or per workspace? What counts towards storage? What do extra storage and workspaces cost? 2. Can clients connect their own Google Drive, Dropbox, iCloud, OneDrive, 
  - founder: Hi Marcus, thanks! 1. 50 GB is shared across all 15 workspaces. Only uploaded files count (documents, recordings, images). Guide text and chats don't. No paid add-ons for now. If you get close, just message me. 2. Not yet. Today you can add files, recordings, websites and notes. Once you're in, tell me which ones you need and we can add them. 3. No
- 2026-11-30 **Downloading from Company Scribe?** I wanted to confirm whether the manuals can be downloaded. From what I understand, this is a hosted platform where manuals are created online and accessed through a web app. Anyone with the relevant link can then view the manual and follow the step-b
  - founder: Hey, to answer your questions: - Storage: 5 / 25 / 50 GB per tier, shared across all your workspaces. Only uploaded files and images count. Manual text doesn't. - Export: any manual can be downloaded as PDF or Word, as often as you like. - PDF: same content and steps, with screenshots. It's laid out for paper, so it's not pixel-identical to the web
- 2026-12-10 **Reseller Roadmap: Stripe, PayPal, MCP, Automated Onboarding and Advanced Agency Dashboard** Hi Abylay, Are you planning to introduce more comprehensive reseller functionality, including: 1. tripe and PayPal integration for recurring subscription payments. 2. Automated customer registration, onboarding and workspace provisioning. 3. Custom s
  - founder: Hi Marcus, yes, all six are on the roadmap, and they'll be included in existing lifetime licences at no extra cost. Order: Stripe subscriptions, self-signup and automatic workspace setup come first, then custom plans and limits, then the agency dashboard (customers, revenue, storage, access). Agency-wide branding and workspace templates come alongs
- 2026-12-07 **INTERESTING...** Hi there, interesting premise! A while label SOP platform... love it ;-) 1. can we invite clients into their workspace so we can collaborate on the documentation together with a client? 2. Also if a client has multiple departments, can we have mutlip
  - founder: Hey, thanks! 1. Yes. Invite your client into their workspace as an editor, and you write the docs together. You can also ask them to review a draft and leave comments before it's published. 2. Yes. Make a folder per department, then a team per department, and give each team access to its own folder. Each department sees only its SOPs, and you still

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 2 | |
| Real limits | 10 | 4 | |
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

_Next: read full Q&A with `python3 qa_fetch.py companyscribe` then `python3 qa_scan.py companyscribe`._
