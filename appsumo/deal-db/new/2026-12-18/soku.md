# Soku  
https://appsumo.com/products/soku/

**Why in this batch:** end date 2026-12-18T05:59:59Z -> 2026-12-21T05:59:59Z  
**Fetched:** 2026-12-18T06:32:04-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: License Tier 1 at $59.0 (Plus price on listing: $53.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 5
- Rating: 4.00 from 7 reviews; distribution {'1': 1, '2': 0, '3': 1, '4': 1, '5': 4}; questions 63; buyers 112
- Vendor founded: 2024-07-22; dates {'start_date': '2026-12-18T00:00:00-06:00', 'end_date': '2026-12-20T23:59:59-06:00', 'schema_end_date': None, 'timer_reason': {'reason': 'Plus access ending', 'messaging': {'extra_large': 'Plus access ends in', 'large': 'Plus access ends in', 'medium': 'Plus access ends in', 'small': 'Plus access ends in', 'info_tip': "Plus members, this is your last chance to grab this exclusive deal before it's gone!"}, 'sale_ends_at': None}, 'timer_end_date': None}; ending soon: True
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **License Tier 1** $59.0 (Lifetime Deal): Credits per month: 5,000; Brands: 3; Members: 2; Ad accounts per channel: 10
- **License Tier 2** $149.0 (Lifetime Deal): Credits per month: 12,000; Brands: 10; Members: 5; Ad accounts per channel: 25
- **License Tier 3** $249.0 (Lifetime Deal): Credits per month: 20,000; Brands: 25; Members: 15; Ad accounts per channel: 50
- **License Tier 4** $399.0 (Lifetime Deal): Credits per month: 35,000; Brands: 60; Members: 30; Ad accounts per channel: Unlimited
- **License Tier 5** $699.0 (Lifetime Deal): Credits per month: 60,000; Brands: Unlimited; Members: Unlimited; Ad accounts per channel: Unlimited

### Pre-fill: overlap and gap
- AppSumo subcategory `marketing-management` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)
- Previously scored theme: ads (AI ads agent)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions make but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/4 entry-tier items are No/0. Key: Credits per month: 5,000; Brands: 3; Members: 2; Ad accounts per channel: 10
- Vendor health: **2** - 7 reviews, 4.00 avg; founded 2024-07
- Price/budget fit: **3** - Entry $59 vs ~$100 November discretionary (no business tool budget); refund 60 days

> AppSumo review summary: Customers appreciate Soku, praising its ability to connect to existing ad accounts and monitor key metrics in real-time, which helps prevent issues like burned-out creatives and wasted budgets. Its features are designed to streamline decision-making, allowing ad managers to focus on judgment calls rather than constant monitoring. While some users have noted challenges with high credit consumption and occasional slow performance during setup, the overall feedback remains positive, highlighting Soku as a valuable tool for marketers. With a 60-day money-back guarantee, it's worth giving this innovative solution a try!

### FAQ (first 6)
- **What does Soku actually do?** Soku connects to the ad accounts you authorize, finds what is costing you money, and then makes the change in the platform: pausing an ad, moving budget, adding negative keywords, launching a new ad. Every change carries the numbers that justified it, and you decide which ones it can make on its own
- **Which channels does Soku cover?** Ads first. Google Ads, Meta, and TikTok are the core. GA4, Shopify, and Search Console connect for context, so conversions and revenue line up with what you spent to get them.
- **Can it spend or change my accounts without asking?** It can, once you turn that on. Read access is the default and is all Soku needs to audit and report. Write-capable workflows are enabled separately, and each action carries a risk tier, so routine changes can run on their own while anything that raises spend waits for a one-tap approval. Every actio
- **What happens on day one?** Soku scans the accounts, campaigns, and ad groups you authorize, summarizes where cost and conversions sit today, and flags the segments worth looking at first. From there you decide which monitors to arm and which automations to schedule.
- **Can I start with analysis-only access?** Yes, and that is the default. You can add approval-gated actions later, one workflow at a time, once you have seen how the recommendations hold up on your own accounts.
- **Which data sources can it connect to?** Meta Ads, Google Ads, TikTok Ads, GA4, Shopify, and Search Console. Budget changes, pausing, and new ads work across Google, Meta, and TikTok; negative keywords and bid adjustments are Google, and ad set edits are Meta.

### Top Q&A
- 2026-12-10 **Will the roadmap be updated?** I noticed your product roadmap hasn't been updated since October 21, 2026, and it currently feels a bit static. While the AI agent is fascinating, I have concerns about its long-term development, as there is little public information regarding future
  - founder: Hi TetanicRaptor, thanks for raising this. It's fair. You're right that the public pages are behind: the roadmap page was last updated October 26 and the public changelog stops at November 18. Development has not stopped. Some of what has shipped to every plan since the roadmap was last updated: - Dashboard: compare any period to the previous year,
- 2026-12-10 **Brand voice language only see 3: English, Chinese, Arabic... How about others? Can I manually add more?** 
  - founder: Hi Vincent, the Brand voice language list is English, Chinese and Arabic today, and you can't add another language to it yourself. That setting only picks the language Soku uses when it analyzes your website and writes your brand profile. It doesn't limit what Soku writes for you: - In Soku Chat, ask for the language you want (e.g. "write these Met
- 2026-12-15 **Your AutoPilot Feature is very impressive. Can't you explain this feature more?** We’ve tested the autopilot feature twice now and have seen mixed results. Could you clarify the core objectives of this feature and share what further development is planned to refine it? While it shows great potential as a beta, we are finding it di
  - founder: Hi TetanicRaptor, thanks for trying Autopilot twice and telling us the results were mixed. Autopilot is the part of Soku that checks your connected ad accounts in the background. You can set ongoing or time-bound goals, watch for metric changes, and turn on routines such as the Daily Performance Report or Weekly Creative Review. Those routines writ
- 2026-10-19 **What would need to happen for you to add 3rd party MCP connections to the platform during this campaign?** Given you're on appsumo I'm sure you understand that most users here have other appsumo products. Our CRM, Project management sites, other analytics tools are other appsumo products vs mainstream like hubspot etc. I purchased your highest tier as I d
  - founder: Fair ask, and you've got it. We're turning on custom MCP sources for your workspace: you'll be able to add your own MCP server (your CRM's MCP, etc.) to a brand, and the agent can pull from it, with write actions still asking for your approval. To switch it on, email me at william@nex.ad with the email you use for Soku and the workspace name, and I
- 2026-12-10 **What is the future of Nexad, your parent company?** As Soku is positioned as a flagship product rather than the entirety of Nexad’s business, I am concerned about the long-term sustainability of this lifetime deal. Specifically, what assurances can you provide that Soku will remain a priority and cont
  - founder: Hi TetanicRaptor, these are reasonable things to ask about any lifetime deal. No company, Nexad included, can honestly promise its future in a Q&A answer, so instead of assurances, here is what you can check today: - So far, new Soku features have shipped inside the Soku app itself, not in a separate product, and reached AppSumo plans the same day 

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 2 | |
| Real limits | 10 | 5 | |
| Vendor health | 10 | 2 | |
| Passive fit | 15 |  | |
| Bots that would use it | 5 |  | |
| Side-hustle angle | 5 |  | |
| Price/budget fit | 10 | 3 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py soku` then `python3 qa_scan.py soku`._
