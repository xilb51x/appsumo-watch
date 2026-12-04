# ZeroWork  
https://appsumo.com/products/zerowork/

**Why in this batch:** end date 2026-12-04T18:00:00Z -> None  
**Fetched:** 2026-12-04T14:51:14-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: License Tier 1 at $109.0 (Plus price on listing: $98.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 4
- Rating: 4.81 from 220 reviews; distribution {'1': 5, '2': 3, '3': 4, '4': 4, '5': 204}; questions 1004; buyers 7336
- Vendor founded: 2022-04-04; dates {'start_date': '2026-12-04T12:00:18.819516-06:00', 'end_date': None, 'schema_end_date': '2027-12-04T13:50:06.390551-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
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
- Vendor health: **4** - 220 reviews, 4.81 avg; founded 2022-04
- Price/budget fit: **0** - Entry $109 vs ~$100 November discretionary (no business tool budget); refund 60 days — over budget

> AppSumo review summary: Customers appreciate ZeroWork, praising its robust automation capabilities and the advanced AI integration that enhances workflow creation. Users value how it effectively handles complex tasks like data scraping, lead generation, and social media management without requiring coding skills. The platform has evolved significantly, addressing many previous limitations, and now offers a solid foundation for enterprise-level processes. While there may still be a learning curve for some users, the feedback indicates that the tool is highly reliable and efficient. With a 60-day money-back guarantee, it's a compelling option for anyone looking to streamline their automation tasks.

### FAQ (first 6)
- **What is ZeroWork and what can it automate?** ZeroWork lets you automate any website with TaskBots: automations that click, type, scroll and copy data in a real browser, the same way you would. If you can do it by hand on a website, a TaskBot can most likely do it for you. Typical stuff people build: scraping leads, enriching lists, filling for
- **How do I get started with ZeroWork and install the agent?** Three steps. 1) Install the Desktop Agent on the computer that should run your TaskBots and log in. 2) Open the ZeroWork web app at creator.zerowork.io and create your first TaskBot by dragging blocks onto the canvas. 3) Hit run and watch the browser do its thing. If you'd rather let AI build for yo
- **Can I use AI to build my automations?** Yes. Connect your AI assistant (Claude, ChatGPT, Cursor, whatever speaks MCP) to ZeroWork and describe the task in plain English. The AI doesn't just guess a workflow: it opens the real page, looks at it, builds the blocks, verifies them against a live website before saving anything to your workflow
- **Do I spend a lot of AI tokens when using ZeroWork?** Good news: no. You only need AI to build or fix a TaskBot. The runs themselves are deterministic, same steps every time, no AI involved, so they burn zero tokens no matter how often you run them. If you add an Ask AI block, that block does call a model on every run, but you can point it at a local m
- **How do I automate websites that need a login?** Yes. Drop an Ask AI block at any step. It takes whatever your TaskBot has at that point (a scraped profile, a post, a row from your table) and sends it to a model with your prompt. So every DM, comment or reply can be written for that one person instead of from a template. You bring your own API key
- **Can my automations use AI while they run?** You can generate a webhook link in TaskBot settings and trigger runs via GET or POST from third-party apps (Zapier, Make, Pabbly, etc.). Any JSON payload sent in a POST is saved in the built-in variable zw_webhook_data (as stringified JSON), and you can also map payload keys to TaskBot variables or 

### Top Q&A
- 2026-12-03 **Disable Autostart** I have downloaded and installed the latest version of ZeroWork. On every boot up (MacOS), ZeroWork is automatically started and has an entry in the menu bar. I have checked all places where this behaviour could be disabled but I was unable to find it
  - founder: Hi Maesk 👋 ZeroWork doesn't register itself to start at login, which is why you couldn't find a setting for it. Most likely you have ZeroWork connected to an AI app (Claude, Cursor, or similar) via MCP. Our MCP runs through the ZeroWork Desktop Agent because the Agent is what opens browsers and runs your TaskBots on your device. So whenever an AI a
- 2026-12-04 **Technical Question for ZEROWORK** 8. Can the ZeroWork Desktop Agent automatically restart and become available for webhook-triggered TaskBots following a VPS reboot? 9. Can we convert our existing free trial account to the AppSumo Tier 3 lifetime licence without losing our existing T
  - founder: 8. The Agent doesn't start by itself after a VPS reboot. You can set that up yourself, though: On Windows, add a shortcut to the ZeroWork Agent to the startup folder (press Win + R and enter shell:startup); on Linux, add the Agent to your desktop environment's startup applications. Startup apps only launch once the user is logged in, so also enable
- 2026-12-03 **Can’t upgrade to the next tier** I bought tier 2 and wanted to go up to tier 3 but despite redeeming my licence days ago, I can’t upgrade, it says unavailable? Secondly I installed ZeroWork on my VPs but it keeps loosing connection with my browser based zerowork. It’s constantly loo
  - founder: ZeroWork is in the final hours of its AppSumo campaign, and for the last 2 days, it's available to AppSumo Plus members only. This is likely why you're unable to upgrade. In case you mainly wanted to upgrade for the additional Agents, you can still purchase extra Agents separately while the campaign is active: https://creator.zerowork.io/appsumo-ag
- 2026-12-02 **ZEROWork capabilities** Hi Diana, We are building an AI-powered automation ecosystem across 18 digital products using Rerun, Claude Code, ChatGPT, TaskMagic and Albato. Before purchasing ZeroWork, could you clarify: 1. Can Claude Code build, test and repair TaskBots via MCP
  - founder: Hi there! 👋 1. Yes. Claude Code can build, test and fix TaskBots via our MCP server. Claude Pro works. Here's how to connect: https://docs.zerowork.io/build-with-ai/connect-to-mcp 2. Yes. You can install the ZeroWork Desktop Agent on a Linux VPS/cloud machine and run TaskBots there without keeping your own computer on. The machine needs a supported
- 2026-12-03 **Does it work with browser llm not just desktop** Can I use this product for genspark, or even manus so I can use it to go into my aliexpress account and facebook library and do research on products that I am researching for my shopify store, I hope it does.
  - founder: Hi there! 👋 Right now the ZeroWork MCP works with desktop AI apps only, not with browser-based ones. The ZeroWork Agent runs on your computer and the AI app connects to it locally, which a cloud-based tool running in a browser tab (such as the web versions of Genspark or Manus) cannot do. It works out of the box with Claude Desktop, Claude Code and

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
