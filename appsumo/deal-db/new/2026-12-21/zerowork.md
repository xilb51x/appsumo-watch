# ZeroWork  
https://appsumo.com/products/zerowork/

**Why in this batch:** end date 2027-01-06T05:59:59Z -> 2027-01-27T05:59:59Z  
**Fetched:** 2026-12-21T06:32:17-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: License Tier 1 at $109.0 (Plus price on listing: $98.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 4
- Rating: 4.82 from 224 reviews; distribution {'1': 5, '2': 3, '3': 4, '4': 4, '5': 208}; questions 1019; buyers 7367
- Vendor founded: 2022-04-04; dates {'start_date': '2026-12-04T12:00:18-06:00', 'end_date': '2027-01-26T23:59:59-06:00', 'schema_end_date': None, 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **License Tier 1** $109.0 (Lifetime Deal): TaskBots: 75; Scheduling: Every 5 minutes; Desktop Agents: 1; Whitelabel: No; BYOK: Yes; No-code visual builder: Yes; Al TaskBot builder: Yes; MCP access: Yes; Agentic automation: Yes; Browser automation & web scraping: Yes; Advanced bypass bot detection mode: Yes; Human authenticity: Yes; Native tables: Yes; Custom JavaScript + ZeroWork API: Yes
- **License Tier 2** $229.0 (Lifetime Deal): TaskBots: Unlimited; Scheduling: Every 5 minutes; Desktop Agents: 1; Whitelabel: No; BYOK: Yes; No-code visual builder: Yes; Al TaskBot builder: Yes; MCP access: Yes; Agentic automation: Yes; Browser automation & web scraping: Yes; Advanced bypass bot detection mode: Yes; Human authenticity: Yes; Native tables: Yes; Custom JavaScript + ZeroWork API: Yes
- **License Tier 3** $359.0 (Lifetime Deal): TaskBots: Unlimited; Scheduling: Every 30 seconds; Desktop Agents: 2; Whitelabel: No; BYOK: Yes; No-code visual builder: Yes; Al TaskBot builder: Yes; MCP access: Yes; Agentic automation: Yes; Browser automation & web scraping: Yes; Advanced bypass bot detection mode: Yes; Human authenticity: Yes; Native tables: Yes; Custom JavaScript + ZeroWork API: Yes
- **License Tier 4** $609.0 (Lifetime Deal): TaskBots: Unlimited; Scheduling: Every 30 seconds; Desktop Agents: 5; Whitelabel: Yes; BYOK: Yes; No-code visual builder: Yes; Al TaskBot builder: Yes; MCP access: Yes; Agentic automation: Yes; Browser automation & web scraping: Yes; Advanced bypass bot detection mode: Yes; Human authenticity: Yes; Native tables: Yes; Custom JavaScript + ZeroWork API: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `no-code-automation` -> capability pool `automation_glue` (capability-pools.md section 20)
- Owned tools in that pool (capabilities.csv): Activepieces [Med] License Tier 3 x1; ZeroWork [Med (High once hosted)] License Tier 3 x1; Twidget.io [Med] Business Plan (Code-based x3 -> 3 Codes); Toone [unrated] Toone Pro lifetime; AnyOAuth [unrated] Agency lifetime (3 codes)
- **Name matches an owned tool:** ZeroWork -> likely ALREADY OWNED or an upgrade

### Auto-scores (0-5)
- API/webhook/MCP in tier: **5** - Entry tier lists: MCP access: Yes; Custom JavaScript + ZeroWork API: Yes; Google Sheets + API integrations: Yes
- Real limits: **5** - 1/19 entry-tier items are No/0. Key: TaskBots: 75; Scheduling: Every 5 minutes; Desktop Agents: 1; Whitelabel: No
- Vendor health: **4** - 224 reviews, 4.82 avg; founded 2022-04
- Price/budget fit: **0** - Entry $109 vs ~$100 November discretionary (no business tool budget); refund 60 days — over budget

> AppSumo review summary: ZeroWork has evolved beyond a thin layer over an automation library, with its own anti-detect technology, sticky profiles, multi-account infrastructure, and browser launcher. Its AI can build, test, and repair TaskBots, while completed bots run without AI or consuming AI tokens. An AI Agent can also be added to specific steps, use logged-in browser profiles, connect to external apps via MCP, and help TaskBots recover from website changes. Extra lifetime Agents are available for $89 each after license activation. The founders encourage users to try the updated product and share feedback.

### FAQ (first 6)
- **What is ZeroWork and what can it automate?** ZeroWork lets you automate any website with TaskBots: automations that click, type, scroll and copy data in a real browser, the same way you would. If you can do it by hand on a website, a TaskBot can most likely do it for you. Typical stuff people build: scraping leads, enriching lists, filling for
- **How do I get started with ZeroWork and install the agent?** Three steps. 1) Install the Desktop Agent on the computer that should run your TaskBots and log in. 2) Open the ZeroWork web app at creator.zerowork.io and create your first TaskBot by dragging blocks onto the canvas. 3) Hit run and watch the browser do its thing. If you'd rather let AI build for yo
- **Can I use AI to build my automations?** Yes. Connect your AI assistant (Claude, ChatGPT, Cursor, whatever speaks MCP) to ZeroWork and describe the task in plain English. The AI doesn't just guess a workflow: it opens the real page, looks at it, builds the blocks, verifies them against a live website before saving anything to your workflow
- **Do I spend a lot of AI tokens when using ZeroWork?** Good news: no. You only need AI to build or fix a TaskBot. The runs themselves are deterministic, same steps every time, no AI involved, so they burn zero tokens no matter how often you run them. If you add an Ask AI block, that block does call a model on every run, but you can point it at a local m
- **How do I automate websites that need a login?** Yes. Drop an Ask AI block at any step. It takes whatever your TaskBot has at that point (a scraped profile, a post, a row from your table) and sends it to a model with your prompt. So every DM, comment or reply can be written for that one person instead of from a template. You bring your own API key
- **Can my automations use AI while they run?** You can generate a webhook link in TaskBot settings and trigger runs via GET or POST from third-party apps (Zapier, Make, Pabbly, etc.). Any JSON payload sent in a POST is saved in the built-in variable zw_webhook_data (as stringified JSON), and you can also map payload keys to TaskBot variables or 

### Top Q&A
- 2026-11-20 **Can TaskBots run on Brazilian sites and keep accents intact in exported data?** The sticky browser profile per account is a smart touch for anyone running several social accounts without getting flagged. Lead lists in Brazil often come from local directories and marketplaces, with accents everywhere (ç, ã, é). Does the export to
  - founder: Yes. TaskBots run in a real browser on your own device. Accents are kept as they appear on the page. I also built a quick TaskBot to scrape a page in Portuguese and can confirm all accents were preserved. ✅
- 2026-12-18 **Need help about upgrading** Hey my email isn't linked in appsumo.com How can I upgrade my plan? Shall I buy a separate can I migrate my plan? Or what
  - founder: Hi there! 👋 To upgrade, you need to use the same AppSumo account you originally purchased ZeroWork with. 1. Go to https://appsumo.com/account/products/ 2. Find ZeroWork 3. Click Actions → Change Plan 4. Select your desired tier. You'll only pay the price difference. 🙂
- 2026-12-18 **Cloud executions** Q1. Can additional Agents purchased for $89 each also be white-labelled, or is branding limited to the five included Agents? Q2. Can I operate 10–20 independently branded Agents for different clients under one ZeroWork account? Q3. Will the $89 lifet
  - founder: Hi there! 👋 1. Yes, additional Agents purchased for $89 can also be white-labeled if you hold Tier 4. Branding isn't limited to the five Agents that Tier 4 includes. 2. Yes, you can run 10–20 Agents for different clients under one ZeroWork account. Each Agent can be installed on a separate client device or VPS, and you can manage their TaskBots cen
- 2026-12-16 **Work laptops** Would this work on work laptops where u create agents or automations? How does it get deployed when nothing can be installed in a work laptop? Is there some way to build a system to hijack the mouse being used?
  - founder: Hi there! 👋 ZeroWork has two parts: you build TaskBots in the web app (nothing to install), and they run through the Desktop Agent, a small desktop app. So to run automations, the Agent has to be installed somewhere. On a work laptop: - On Windows, the Agent can be installed for your user only, which normally needs no admin rights. If your company 
- 2026-12-17 **Struggling to connect Claude Duet** Hi Diana, I recently moved to Claude Duet and struggling how to connect ZW MCP to it.. do you have a clear Server URL for ZW I can enter? thanks /rudy
  - founder: Hi Rudy 👋 There is no server URL. The ZeroWork MCP server runs on your own device inside the Desktop Agent, so it's added as a local server, not as a remote URL. To connect: 1. Open the Desktop Agent tray menu and click "Set up MCP", then "Copy config". 2. Paste the config into the MCP settings of your AI app, or paste it into a chat and ask the AI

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
