# Funkel AI  
https://appsumo.com/products/funkel/

**Why in this batch:** price $49.0 -> $199.0; Plus price $44.1 -> $179.1; tiers [['1 Code', 49.0]] -> [['1 Code', 199.0]]  
**Fetched:** 2026-12-13T21:35:14-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $199.0 (Plus price on listing: $179.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 1
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 2; buyers 12
- Vendor founded: 2026-05-01; dates {'start_date': '2026-11-21T20:55:12.749651-06:00', 'end_date': None, 'schema_end_date': '2027-12-13T20:35:14.388844-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $199.0 (Lifetime Deal): Lifetime access to Funkel: Yes; Credits per month: 100; Products: 1; AI lead finder agents: 1; Sender accounts: 1; Campaigns: Unlimited; AI-drafted outreach: Yes; Lead discovery and review: Yes; LinkedIn + email outreach: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `sales-outreach` -> capability pool `lead_data` (capability-pools.md section 8)
- Owned tools in that pool (capabilities.csv): Influencify [Low] License Tier 1 x1; LeadRocks [Low] Code-based x1 -> 1 Code
- **NO-GO hint:** text matches a ruled-out category (reviews/reputation, done-for-you, lead lists, SEO reports). Default Skip.

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions webhook/zapier/make/n8n but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/9 entry-tier items are No/0. Key: Credits per month: 100; Products: 1; AI lead finder agents: 1; Sender accounts: 1
- Vendor health: **0** - 0 reviews; founded 2026-05
- Price/budget fit: **0** - Entry $199 vs ~$100 November discretionary (no business tool budget); refund 60 days — over budget

### FAQ (first 6)
- **How is Funkel different from Lemlist or Apollo?** Lemlist and Apollo give you the raw materials: a contact database, a sequencer, templates. You still have to decide who to message, what to write, and when to follow up. Funkel runs as an agent that makes those decisions itself. You give it your ICP once, and it discovers new leads daily, writes the
- **Will my LinkedIn account get banned or restricted?** Funkel respects LinkedIn's official limits as a hard ceiling and paces invites well under what triggers warnings. The exact cap depends on your LinkedIn tier (typically 40 to 150 invites per week); Funkel reads what your account allows and stays under it. Everything happens through your real account
- **What integrations are included?** LinkedIn for outreach and invites, Gmail and Outlook for email through your own mailbox, Telegram, Slack for lead notifications, and HubSpot for CRM sync. Also Zapier, n8n, Make, and custom webhooks for connecting to anything else you use.
- **Do I need my own LinkedIn account and email?** Yes. Funkel connects to your existing LinkedIn account and your own Gmail or Outlook mailbox. The accounts stay yours, which means the relationships and reply history stay with you, not locked inside Funkel.
- **How does the AI choose who to contact?** You describe your ICP in plain language (e.g. "founders of B2B SaaS companies doing $50k to $1M MRR"). Funkel generates a set of signals (job titles, company attributes, engagement patterns) that you can toggle on or off. The agent watches those signals and surfaces leads as it finds them, each with
- **How fast can I get started?** Five minutes. Paste your product URL, review the auto-generated ICP, connect your LinkedIn account and mailbox, hit launch. The agent starts discovering leads within the first hour.

### Top Q&A
- 2026-11-28 **How much do addtional credits cost, and what costs credits?** 
  - founder: Hi Allen. The deal includes 100 credits every month, and unused credits roll over. Extra credits are one-time packs: - 500 credits: $25 - 1,000 credits: $40 - 2,500 credits: $75 - 5,000 credits: $135 - 10,000 credits: $250 - 20,000 credits: $450 These things use credits: - Each message in the Funkel AI chat: 1 credit - Each AI rewrite of a message 
- 2026-11-28 **The deal mentions one finder agent, what will i not be able to do?** The listing gives the impression you will be able to run a full campaign, but finding the leads is just part of a campaign, what about followup, etc. I see 6 agent on your homepage.
  - founder: Hi Allen, thanks for asking. You can run a full campaign with this deal. The "1 finder agent" limit is only about lead discovery. The 6 specialists on our homepage are the parts of one campaign. All 6 are included: - Lead Finder: finds leads for you. The deal includes 1 finder with 40 LinkedIn leads a month. - Message Writer: writes the first messa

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
| Price/budget fit | 10 | 0 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py funkel` then `python3 qa_scan.py funkel`._
