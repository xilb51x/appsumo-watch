# Cogny  
https://appsumo.com/products/cogny/

**Why in this batch:** rating None -> 4  
**Fetched:** 2026-12-28T06:31:55-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Tier 1 (Solo) at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 4
- Rating: 4.00 from 1 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 1, '5': 0}; questions 4; buyers 5
- Vendor founded: 2022-12-01; dates {'start_date': '2026-12-23T07:50:02-06:00', 'end_date': '2027-01-06T12:00:00-06:00', 'schema_end_date': None, 'timer_reason': {'reason': 'Price increase', 'messaging': {'extra_large': 'Price increases in', 'large': 'Price increases in', 'medium': 'Price increases in', 'small': 'Price increases in', 'info_tip': 'Grab this exclusive deal before the price increases!'}, 'sale_ends_at': None}, 'timer_end_date': None}; ending soon: True
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Tier 1 (Solo)** $49.0 (Lifetime Deal): AI credits per month: 150; Connected marketing channels: 3 (Search Console, LinkedIn Ads, Bing Webmaster); Active loops: 1; Workspaces: 1; Outbound webhooks: No; MCP + CLI access with API keys: No
- **Tier 2 (Solo)** $119.0 (Lifetime Deal): AI credits per month: 400; Connected marketing channels: All channels in the Cogny catalog, as available; Active loops: 2; Workspaces: 1; Outbound webhooks: No; MCP + CLI access with API keys: No
- **Tier 3 (Solo)** $229.0 (Lifetime Deal): AI credits per month: 600; Connected marketing channels: All channels in the Cogny catalog, as available; Active loops: 5; Workspaces: 3; Outbound webhooks: Yes; MCP + CLI access with API keys: No
- **Tier 4 (Solo)** $449.0 (Lifetime Deal): AI credits per month: 1,500; Connected marketing channels: All channels in the Cogny catalog, as available; Active loops: 10; Workspaces: 10; Outbound webhooks: Yes; MCP + CLI access with API keys: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `paid-ads-retargeting` -> capability pool `ads_mgmt` (capability-pools.md section 18)
- Owned tools in that pool (capabilities.csv): Adsby [Low] License Tier 1 x1; Adscook [Low] License Tier 2 x1; Fraud Blocker [Low] License Tier 3 x1; SpeedPPC [Low] License Tier 1 x1

### Auto-scores (0-5)
- API/webhook/MCP in tier: **1** - Entry tier says: Outbound webhooks: No; MCP + CLI access with API keys: No
- Real limits: **4** - 2/6 entry-tier items are No/0. Key: AI credits per month: 150; Connected marketing channels: 3 (Search Console, LinkedIn Ads, Bing Webmaster); Active loops: 1; Workspaces: 1
- Vendor health: **1** - 1 reviews, 4.00 avg; founded 2022-12
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What does Cogny do?** Cogny turns your marketing data into shipped changes and gives every change a verdict. It connects to marketing, analytics, CRM, commerce, and CMS tools, proposes the next change from your data, ships it after you approve, and measures it in your own data, closing it as worked, partial, didn't work,
- **What is lifetime access?** You pay once and keep access to your tier's credits, channels, loops, and workspaces forever, including all current and future skills. AppSumo's standard 60-day money-back guarantee applies.
- **How do AI credits work?** AI credits power Cogny’s own AI work: the built-in marketing chat with prompt-driven analysis, loop runs, the measurement of each change you ship, and AI image generation. Standard MCP calls from your own AI use no credits. Credits vary widely per chat, and power users average around 300-400 credits
- **What are loops?** A loop is a scheduled autonomous job with per-run impact tracking. A chat that worked can run again as a loop on your schedule. Active loops scale from 1 on Tier 1 to 10 on Tier 4.
- **Which marketing channels can I connect?** Tier 1 connects 3 marketing channels: Search Console, LinkedIn Ads, and Bing Webmaster. Tiers 2, 3, and 4 connect all channels in the Cogny catalog, as available.
- **How does Cogny measure whether a change worked?** Every change gets a verdict in your own data: worked, partial, didn't work, or inconclusive. Changes are measured after three days for ads and seven days for content and SEO. The tasks board runs this automated impact analysis on every completed action and loop run, with shareable results. Every cha

### Top Q&A
- 2026-12-24 **Can I also use other analytics software that is not listed in your directory of integrations?** I don’t use Google Analytics. Instead, I use Firstlytics. It also has an MCP connection. Can I use that as a source with you guys instead? Will it work properly? And what is the difference between using ChatGPT with GSC, GA4 and Seo Tool connected vi
  - founder: Thanks for asking. Firstlytics is not in our catalog, so I can't promise it works. Cogny does let you add any MCP server as a custom source in Settings, as long as it is reachable over https and speaks Streamable HTTP, so if Firstlytics' MCP does that you can connect it yourself. We have not tested it. Analytics tools we support directly besides GA
- 2026-12-23 **Cogny's playbook questioned** Does Cogny's advice follow your published playbooks, or does it draw on internal knowledge that's proven to yield better results? I ask because I found the playbooks impractical. The Google Ads optimization playbook, for example, largely repeats Goog
  - founder: You are right on both points, and thank you for reading that closely. The Google Ads playbook is an article on our site from early 2025. It still recommends similar audiences, which Google has since removed, and the 40 to 65% ROAS figure in it has no source. We are correcting the article. The product does not run from that article. Its advice comes
- 2026-12-24 **Can Cogny respect a specific website subdirectory?** Me again... on a trail. But unfortunately fell at the first hurdle... I entered a specific product page during onboarding, but Cogny analysed the parent domain. I also tried setting the full URL via MCP (set_website), which returned only the root dom
  - founder: Thanks for testing this so carefully. You have read it correctly: today the website setting keeps only the domain, so the automatic Brand & Context build reads the partner's homepage and not your client's product page. set_website does the same. There is no setting yet that limits the build to a path. What works for your case today: 1. Write the bu
- 2026-12-24 **Site pre--launch, Unattended, Lovable, Credits Questions** Hi folks, I’m considering Tier 4 for my AI workforce and multiple businesses. 1. Can I track competitor mentions and citations before launching a website, with Swiss-targeted prompts in German, French and Italian? Consumer AI interfaces or APIs? Plan
  - founder: Thanks for the detailed questions. 1. Yes, you can run checks before a site is live: a check needs a prompt and a brand name, and competitors can be given by name. You get mentions and rank among competitors; citations of your own site need a domain. Prompts can be in any language, and a country code localises the search for ChatGPT, Claude and Per

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 1 | |
| Real limits | 10 | 4 | |
| Vendor health | 10 | 1 | |
| Passive fit | 15 |  | |
| Bots that would use it | 5 |  | |
| Side-hustle angle | 5 |  | |
| Price/budget fit | 10 | 3 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py cogny` then `python3 qa_scan.py cogny`._
