# Soku  
https://appsumo.com/products/soku/

**Why in this batch:** now ENDING SOON  
**Fetched:** 2026-12-04T06:31:44-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: License Tier 1 at $59.0 (Plus price on listing: $53.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 5
- Rating: 4.00 from 6 reviews; distribution {'1': 1, '2': 0, '3': 1, '4': 0, '5': 4}; questions 58; buyers 103
- Vendor founded: 2024-07-22; dates {'start_date': '2026-10-19T07:50:05-05:00', 'end_date': '2026-12-17T23:59:59-06:00', 'schema_end_date': None, 'timer_reason': {'reason': 'General access ending', 'messaging': {'extra_large': 'Deal ends in', 'large': 'Deal ends in', 'medium': 'Deal ends in', 'small': 'Deal ends in', 'info_tip': "This deal is only in our store for a limited time. Don't miss out!"}, 'sale_ends_at': None}, 'timer_end_date': None}; ending soon: True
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
- Vendor health: **2** - 6 reviews, 4.00 avg; founded 2024-07
- Price/budget fit: **3** - Entry $59 vs ~$100 November discretionary (no business tool budget); refund 60 days

> AppSumo review summary: Customers appreciate Soku, praising its ability to connect to existing ad accounts and monitor key metrics in real-time, which helps identify issues like burned-out creatives promptly. Users value the insightful analytics that highlight wasted spend and the customizable approval processes that ensure they remain in control. Some users noted minor drawbacks, such as the tool's credit consumption and occasional slow performance. However, the overall sentiment is positive, making Soku a compelling choice for marketers looking to reclaim time spent on manual checks and enhance their campaign management. With a 60-day money-back guarantee, it's worth giving Soku a try!

### FAQ (first 6)
- **What does Soku actually do?** Soku connects to the ad accounts you authorize, finds what is costing you money, and then makes the change in the platform: pausing an ad, moving budget, adding negative keywords, launching a new ad. Every change carries the numbers that justified it, and you decide which ones it can make on its own
- **Which channels does Soku cover?** Ads first. Google Ads, Meta, and TikTok are the core. GA4, Shopify, and Search Console connect for context, so conversions and revenue line up with what you spent to get them.
- **Can it spend or change my accounts without asking?** It can, once you turn that on. Read access is the default and is all Soku needs to audit and report. Write-capable workflows are enabled separately, and each action carries a risk tier, so routine changes can run on their own while anything that raises spend waits for a one-tap approval. Every actio
- **What happens on day one?** Soku scans the accounts, campaigns, and ad groups you authorize, summarizes where cost and conversions sit today, and flags the segments worth looking at first. From there you decide which monitors to arm and which automations to schedule.
- **Can I start with analysis-only access?** Yes, and that is the default. You can add approval-gated actions later, one workflow at a time, once you have seen how the recommendations hold up on your own accounts.
- **Which data sources can it connect to?** Meta Ads, Google Ads, TikTok Ads, GA4, Shopify, and Search Console. Budget changes, pausing, and new ads work across Google, Meta, and TikTok; negative keywords and bid adjustments are Google, and ad set edits are Meta.

### Top Q&A
- 2026-12-02 **Can you help clarify?** I'd like to have media buying and creative production in one tool, and I'm not sure whether Soku is built for that. Your Solutions pages seem to focus only on media buying. Can you help me better understand Soku's scope, positioning and strategy?
  - founder: Hi, thanks for asking. You're right that our Solutions pages lean almost entirely on media buying and barely mention making the creative, which undersells the product. Soku is built to do both in one place: creative production is a full part of it, not an add-on. Creative production (the Creatives section of each brand): - Generate images and video
- 2026-11-30 **Beginners video guide, community etc.** Hi, I was looking for some videos for beginners and practically did find any, same with a community (Discord, fb group...) do you plan to create some
  - founder: Thanks for asking. You're right: today there are no beginner videos and no community group (Discord, Facebook or similar). Here is what exists now: - Written guides at soku.ai/docs. Start with Quickstart, which takes you from sign-up to a first result in a few minutes, then "Working in a brand" for a tour of the app. - Inside the app, you can ask t
- 2026-12-01 **BYOK** is BYOK still planned? Could you confirm yes or no and whether it covers all modalities?
  - founder: Hi, a straight answer: no, it isn't a committed plan. Bringing your own AI model key is on our public roadmap (soku.ai/docs/roadmap) under "Requested (not committed)": several buyers have asked and we're weighing it, but we haven't committed to a release date or to which modalities it would cover. Soku's built-in chat, AI-powered automations, and i
- 2026-12-01 **Few implementation questions** ## Multilanguage (more than one language) Brands What is the best practise to handle it - shall I create Brand of each market? If I create separate brands is it possible to handle it with a prompt at the same time, e.g.: decrease budget of all campai
  - founder: Hi Ludo, thanks, these are good questions. Brands per market: yes, a brand per market is what we'd recommend when each market has its own ad accounts, budget or currency. Each brand has its own chat history, automations and dashboard, and works with the ad accounts assigned to it. Dashboards don't convert between currencies, so one currency per bra
- 2026-11-30 **MCP vs CLI** Being a non-tech person, I have a question about MCP vs CLI: what is the difference between Soku and what can I do with it? Specifically, I use two computers and cannot install anything on one of them. If I add the Soku MCP to Claude Code, can I use 
  - founder: Good question, and the short answer is that you don't need to install anything to use Soku. There are three ways in: - The Soku web app (soku.ai) is the full product in your browser: chat with the Soku agent, the dashboard, scheduled reports and automations, and creating or changing campaigns with your approval. Nothing to install, so it works on b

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
