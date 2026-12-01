# ZeroWork  
https://appsumo.com/products/zerowork/

**Why in this batch:** end date 2026-12-01T18:00:00Z -> 2026-12-04T18:00:00Z  
**Fetched:** 2026-12-01T14:25:47-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: License Tier 1 at $109.0 (Plus price on listing: $98.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 4
- Rating: 4.81 from 219 reviews; distribution {'1': 5, '2': 3, '3': 4, '4': 4, '5': 203}; questions 996; buyers 7294
- Vendor founded: 2022-04-04; dates {'start_date': '2026-12-01T12:00:01-06:00', 'end_date': '2026-12-04T12:00:00-06:00', 'schema_end_date': None, 'timer_reason': {'reason': 'Plus access ending', 'messaging': {'extra_large': 'Plus access ends in', 'large': 'Plus access ends in', 'medium': 'Plus access ends in', 'small': 'Plus access ends in', 'info_tip': "Plus members, this is your last chance to grab this exclusive deal before it's gone!"}, 'sale_ends_at': None}, 'timer_end_date': None}; ending soon: True
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **License Tier 1** $109.0 (Lifetime Deal): TaskBots: 75; Scheduling: Every 5 minutes; Desktop Agents: 1; Whitelabel: No; BYOK: Yes; No-code visual builder: Yes; Al TaskBot builder: Yes; MCP access: Yes; Browser automation & web scraping: Yes; Advanced bypass bot detection mode: Yes; Human authenticity: Yes; Native tables: Yes; Custom JavaScript + ZeroWork API: Yes; Google Sheets + API integrations: Yes
- **License Tier 2** $229.0 (Lifetime Deal): TaskBots: Unlimited; Scheduling: Every 5 minutes; Desktop Agents: 1; Whitelabel: No; BYOK: Yes; No-code visual builder: Yes; Al TaskBot builder: Yes; MCP access: Yes; Browser automation & web scraping: Yes; Advanced bypass bot detection mode: Yes; Human authenticity: Yes; Native tables: Yes; Custom JavaScript + ZeroWork API: Yes; Google Sheets + API integrations: Yes
- **License Tier 3** $359.0 (Lifetime Deal): TaskBots: Unlimited; Scheduling: Every 30 seconds; Desktop Agents: 2; Whitelabel: No; BYOK: Yes; No-code visual builder: Yes; Al TaskBot builder: Yes; MCP access: Yes; Browser automation & web scraping: Yes; Advanced bypass bot detection mode: Yes; Human authenticity: Yes; Native tables: Yes; Custom JavaScript + ZeroWork API: Yes; Google Sheets + API integrations: Yes
- **License Tier 4** $609.0 (Lifetime Deal): TaskBots: Unlimited; Scheduling: Every 30 seconds; Desktop Agents: 5; Whitelabel: Yes; BYOK: Yes; No-code visual builder: Yes; Al TaskBot builder: Yes; MCP access: Yes; Browser automation & web scraping: Yes; Advanced bypass bot detection mode: Yes; Human authenticity: Yes; Native tables: Yes; Custom JavaScript + ZeroWork API: Yes; Google Sheets + API integrations: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `no-code-automation` -> capability pool `automation_glue` (capability-pools.md section 20)
- Owned tools in that pool (capabilities.csv): Activepieces [Med] License Tier 3 x1; ZeroWork [Med (High once hosted)] License Tier 3 x1; Twidget.io [Med] Business Plan (Code-based x3 -> 3 Codes)
- **Name matches an owned tool:** ZeroWork -> likely ALREADY OWNED or an upgrade

### Auto-scores (0-5)
- API/webhook/MCP in tier: **5** - Entry tier lists: MCP access: Yes; Custom JavaScript + ZeroWork API: Yes; Google Sheets + API integrations: Yes
- Real limits: **5** - 1/18 entry-tier items are No/0. Key: TaskBots: 75; Scheduling: Every 5 minutes; Desktop Agents: 1; Whitelabel: No
- Vendor health: **4** - 219 reviews, 4.81 avg; founded 2022-04
- Price/budget fit: **0** - Entry $109 vs ~$100 November discretionary (no business tool budget); refund 60 days — over budget
- Unanswered top questions: 1

> AppSumo review summary: Customers appreciate ZeroWork, praising its robust automation capabilities and the significant advancements made since its initial launch. Users value the AI-driven TaskBot feature that simplifies complex tasks like data scraping, lead generation, and social media management without requiring coding skills. While there may be a learning curve for some advanced automations, the tool's solid foundation and exceptional support from the founder, Diana, help mitigate these challenges. Additionally, users can acquire extra lifetime Agents for a fee, allowing for more flexibility in usage. Overall, ZeroWork is a strong choice for those seeking efficient automation solutions, backed by a 60-day mone

### FAQ (first 6)
- **What is ZeroWork and what can it automate?** ZeroWork lets you automate any website with TaskBots: automations that click, type, scroll and copy data in a real browser, the same way you would. If you can do it by hand on a website, a TaskBot can most likely do it for you. Typical stuff people build: scraping leads, enriching lists, filling for
- **How do I get started with ZeroWork and install the agent?** Three steps. 1) Install the Desktop Agent on the computer that should run your TaskBots and log in. 2) Open the ZeroWork web app at creator.zerowork.io and create your first TaskBot by dragging blocks onto the canvas. 3) Hit run and watch the browser do its thing. If you'd rather let AI build for yo
- **Can I use AI to build my automations?** Yes. Connect your AI assistant (Claude, ChatGPT, Cursor, whatever speaks MCP) to ZeroWork and describe the task in plain English. The AI doesn't just guess a workflow: it opens the real page, looks at it, builds the blocks, verifies them against a live website before saving anything to your workflow
- **Do I spend a lot of AI tokens when using ZeroWork?** Good news: no. You only need AI to build or fix a TaskBot. The runs themselves are deterministic, same steps every time, no AI involved, so they burn zero tokens no matter how often you run them. If you add an Ask AI block, that block does call a model on every run, but you can point it at a local m
- **How do I automate websites that need a login?** Yes. Drop an Ask AI block at any step. It takes whatever your TaskBot has at that point (a scraped profile, a post, a row from your table) and sends it to a model with your prompt. So every DM, comment or reply can be written for that one person instead of from a template. You bring your own API key
- **Can my automations use AI while they run?** You can generate a webhook link in TaskBot settings and trigger runs via GET or POST from third-party apps (Zapier, Make, Pabbly, etc.). Any JSON payload sent in a POST is saved in the built-in variable zw_webhook_data (as stringified JSON), and you can also map payload keys to TaskBot variables or 

### Top Q&A
- 2026-12-01 **How successfuly can this scrape Amazon listings and reviews?** Amazon has some of the best bot detection systems. And although some dedicated scrapers are able to scrape it, many tools struggle. Have you tested it on Amazon or any buyers here who have tested it on Amazon. My specific use case would be bulk proce
  - (no founder reply)
- 2026-12-01 **Agent question** Clarifing question. Is it one agent per business? Per product? please help me understand. TY
  - founder: Hi there! 👋 One Agent means one device (computer or VPS) on which you install and run ZeroWork's Desktop Agent. Each Agent can run as many different TaskBots as you need, including multiple TaskBots simultaneously. You need additional Agents if you want to run TaskBots on multiple devices.
- 2026-12-01 **api clarification** The Default Agent we get does not have an API key. We have to pay $50 a month for agent that comes with a unique API key. I installed and ran the Linux desktop agent on a VPS, but the Default Agent has no API-key option and remains “No device linked”
  - founder: Hi there! 👋 There's absolutely no difference in capabilities between an Agent linked with an API key and one linked without it (the Default Agent). The API key is simply an alternative way of linking an Agent to your account. You log in to the Default Agent with your account credentials (email + password) and extra Agents are logged in to with thei
- 2026-11-19 **Can ZeroWork handle my complete multi-channel YouTube publishing workflow?** I manage multiple YouTube channels and want to automate uploads of large local MP4 files (900 MB–2 GB), thumbnails, titles, descriptions, tags and scheduled publishing through YouTube Studio. Can ZeroWork do this reliably? Can I use my existing AdsPo
  - founder: Hi there 👋 Thanks for expaining your use case. Let me answer your questions one by one. 1. Antidetect browsers. You don't need AdsPower, Dolphin Anty, MoreLogin or BitBrowser profiles, because ZeroWork's built-in sticky profiles do the same thing, without paying for an extra antidetect browser. That said, if you don't want to move your existing pro
- 2026-11-29 **Execution in 2027: Availability and Pricing Across All Lifetime Tiers** Hi Diana, Before purchasing, I'd like to clarify one important point regarding the upcoming cloud execution feature planned for 2027. Will all four current AppSumo lifetime tiers have access to cloud execution once released? Will any cloud execution 
  - founder: Hi there! 👋 Yes, cloud execution will be available to all four AppSumo lifetime tiers. None of the tiers will include cloud execution hours. Cloud runs will be available as a paid add-on. As of now, we don't plan any differences between the tiers regarding cloud execution. I can't guarantee that this won't change as we get closer to release and sta

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 5 | |
| Real limits | 10 | 5 | |
| Vendor health | 10 | 4 | |
| Passive fit | 15 |  | |
| Bots that would use it | 5 |  | |
| Side-hustle angle | 5 |  | |
| Price/budget fit | 10 | 0 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py zerowork` then `python3 qa_scan.py zerowork`._
