# ClientHub  
https://appsumo.com/products/clienthub/

**Why in this batch:** RADAR (labs); rating None -> 5  
**Fetched:** 2026-12-16T15:23:55-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $3.0 (Plus price on listing: $2.7)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: 5.00 from 1 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 1}; questions 11; buyers 309
- Vendor founded: 2025-01-15; dates {'start_date': '2026-11-19T14:06:18.905554-06:00', 'end_date': None, 'schema_end_date': '2027-12-16T14:23:55.173945-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $3.0 (Lifetime Deal): Clients: 5; Projects: 5; Team members: 5; Priority support: No
- **2 Codes** $6.0 (Lifetime Deal): Clients: 10; Projects: 10; Team members: 10; Priority support: Yes
- **3 Codes** $9.0 (Lifetime Deal): Clients: Unlimited; Projects: Unlimited; Team members: Unlimited; Priority support: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `project-management` -> capability pool `project_mgmt` (capability-pools.md section 19)
- Owned tools in that pool (capabilities.csv): Nifty [High] Code-based x1 -> 1 Code

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/mcp but the entry-tier list does not confirm it (unverified)
- Real limits: **4** - 1/4 entry-tier items are No/0. Key: Clients: 5; Projects: 5; Team members: 5; Priority support: No
- Vendor health: **0** - 1 reviews, 5.00 avg; founded 2025-01
- Price/budget fit: **4** - Entry $3 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Is this lifetime access?** Yes. Pay once on AppSumo and keep every feature in your tier, including future updates to those features.
- **What do extra codes change?** Each code raises your limits on clients, projects, and team members: 5 each with one code, 10 with two, and unlimited with three. Two or more codes also include priority support.
- **What happens when I reach my client or project limit?** Your existing clients and projects stay exactly as they are. To add more, stack another code.
- **What is the difference between messages and comments?** Messages are for broader client discussions. Comments belong to a specific ticket, so request details and decisions stay with that work item.
- **Can clients attach files to requests?** Yes. Tickets accept file attachments, including documents and screenshots used to explain or complete a request.
- **Can I connect AI agents or other tools?** Yes. ClientHub has a versioned REST API at /api/v1 with bearer API keys, and a hosted MCP endpoint at getclienthub.com/api/mcp that works with Cursor, Claude, and other MCP clients.

### Top Q&A
- 2026-12-11 **Which languages ​​do you already support?** Which languages ​​do you intend to support? 🤔
  - founder: Currently, clienthub supports English, French, Spanish, and German
- 2026-12-06 **Does Client Hub allow for the creation of multiple custom forms?** Question: Does ClientHub allow for the creation of multiple custom forms? Additional details: I recently purchased Tier 3 and can see the custom fields feature. However, I need to know if the platform supports building various types of forms, such as
  - founder: Hi, and thanks for picking up Tier 3! ClientHub isn't a standalone form builder, but you can get close to what you're describing. Custom fields are attached to tickets, and each field can apply to all projects or only to the projects you choose. That lets you set up a project per form type, such as "Inquiries", "Orders" and "Intake", each with its 
- 2026-12-01 **Does it supports Spanish?** Is there the possibility to change the portal language? Don't mind having the dashboard in English, but my clients speak Spanish. Thanks in advance!
  - founder: That’s definitely on the roadmap! It will be coming soon.
- 2026-11-22 **A few questions** Can I receive files from clients? I need them to send me files such as mp3, docs, etc to begin work on our projects. Do my clients need to log in to access what I am sharing with them? How does it work? I am looking for something with ease of use. Wi
  - founder: Good questions. One by one: Files from clients: Yes. Clients can attach files when they open a request, on comments and in messages. Today that's images, PDF, Word, Excel, text and ZIP files, up to 10 MB each. Audio such as MP3 isn't accepted on its own yet, so zip it for now. Do clients log in? To see their portal, yes. You add each person, they g
- 2026-11-24 **I'm curious if Client Hub CRM could streamline these processes** I run a monetized blog, and I also do freelance work, including writing sponsored content and career services for job seekers. Currently, I use Google Forms for client intake and Square for invoicing. I'm curious if Client Hub CRM could streamline th
  - founder: Hi Jeaneane, Thanks for the clear picture of your setup. Here's where ClientHub fits. Clients and projects: this is the core of it. Each client gets their own space with projects, a Kanban board of tasks, messages and files, so a sponsored-content client and a career-services client never get mixed up. Clients can log in to see progress, send reque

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
| Price/budget fit | 10 | 4 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py clienthub` then `python3 qa_scan.py clienthub`._
