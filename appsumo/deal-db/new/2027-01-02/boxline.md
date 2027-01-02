# Boxline  
https://appsumo.com/products/boxline/

**Why in this batch:** RADAR (labs); rating 5 -> 4.8  
**Fetched:** 2027-01-02T06:31:33-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Tier 1 at $39.0 (Plus price on listing: $35.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 4
- Rating: 4.80 from 5 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 1, '5': 4}; questions 9; buyers 26
- Vendor founded: 2026-10-08; dates {'start_date': '2026-12-19T22:05:56.893656-06:00', 'end_date': None, 'schema_end_date': '2028-01-02T05:08:14.769982-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Tier 1** $39.0 (Lifetime Deal): Browser hours / month: 10; Browser hours / one time: 50; Crawl pages / month: 5,000; Crawl pages / one time: 25,000; Pages per crawl: 1,000; Concurrent sessions: 10; Crawls running at once: 3; Longest session: 2 hrs; Residential proxy / month: ✗; CAPTCHA solves / month: 50; Saved browser profiles: 50; Scheduled agent tasks: 5; Webhook endpoints: 10
- **Tier 2** $119.0 (Lifetime Deal): Browser hours / month: 30; Browser hours / one time: 150; Crawl pages / month: 10,000; Crawl pages / one time: 150,000; Pages per crawl: 2,500; Concurrent sessions: 25; Crawls running at once: 5; Longest session: 6 hrs; Residential proxy / month: ✗; CAPTCHA solves / month: 150; Saved browser profiles: 200; Scheduled agent tasks: 20; Webhook endpoints: 25
- **Tier 3** $279.0 (Lifetime Deal): Browser hours / month: 60; Browser hours / one time: 300; Crawl pages / month: 40,000; Crawl pages / one time: 300,000; Pages per crawl: 10,000; Concurrent sessions: 50; Crawls running at once: 10; Longest session: 12 hrs; Residential proxy / month: 1 GB; CAPTCHA solves / month: 400; Saved browser profiles: 500; Scheduled agent tasks: 50; Webhook endpoints: 50
- **Tier 4** $549.0 (Lifetime Deal): Browser hours / month: 120; Browser hours / one time: 600; Crawl pages / month: 125,000; Crawl pages / one time: 600,000; Pages per crawl: 20,000; Concurrent sessions: 100; Crawls running at once: 15; Longest session: 24 hrs; Residential proxy / month: 2 GB; CAPTCHA solves / month: 1,000; Saved browser profiles: 1,000; Scheduled agent tasks: 100; Webhook endpoints: 100

### Pre-fill: overlap and gap
- AppSumo subcategory `apis-integrations` -> capability pool `automation_glue` (capability-pools.md section 20)
- Owned tools in that pool (capabilities.csv): Activepieces [Med] License Tier 3 x1; ZeroWork [Med (High once hosted)] License Tier 3 x1; Twidget.io [Med] Business Plan (Code-based x3 -> 3 Codes); Toone [unrated] Toone Pro lifetime; AnyOAuth [unrated] Agency lifetime (3 codes); ClickRuntime [unrated] License Tier 1 x2 (1 activated, 1 left unactivated)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **3** - Entry tier lists: Webhook endpoints: 10
- Real limits: **2** - 0/13 entry-tier items are No/0. Key: Browser hours / month: 10; Browser hours / one time: 50; Crawl pages / month: 5,000; Crawl pages / one time: 25,000
- Vendor health: **1** - 5 reviews, 4.80 avg; founded 2026-10
- Price/budget fit: **3** - Entry $39 vs ~$100 November discretionary (no business tool budget); refund 60 days
- Unanswered top questions: 1

### FAQ (first 6)
- **How is usage billed?** By the second, from the moment a session starts until you stop it. There's no per-session fee and no minimum, so a 20-second task costs 20 seconds. A stopped session costs nothing to keep, and you only pay again when you resume it. Browser, shell and crawl usage all bill the same way, on one invoice
- **What happens when I stop a session?** Stopping saves the whole browser (every tab, cookies, local storage and your logged-in state) and the files in /workspace, then frees the machine and stops billing at that second. A stopped session is free and is kept for your plan's retention window of 7 to 90 days. Resume it any time with the same
- **Can I keep my existing Playwright code?** Yes. Every session exposes a standard Chrome DevTools Protocol (CDP) endpoint, so Playwright, Puppeteer, Selenium and other CDP clients connect with a single line. Point them at the session URL instead of a local browser, and your existing scripts run unchanged, now on a cloud browser with proxies, 
- **What is installed on the machine?** A real Chrome browser plus a full Linux shell with bash and sudo. Python, Node and ffmpeg come pre-installed, and you can apt or pip install anything else you need. Browser downloads and shell output share the same /workspace disk, so a file the browser downloads is immediately there for your code t
- **How are sessions isolated?** Every session runs in its own gVisor sandbox and is never shared between customers. Your browser, shell and /workspace disk are fully isolated. Each API key is scoped to a single project, so projects stay separate too. MicroVM isolation is on the roadmap for even stronger separation.
- **What counts as usage?** The seconds a session actually runs, from start until it stops. A browser session is $0.045 an hour. A session with a shell is billed by its machine, about $0.084 an hour on 1 vCPU and 3 GiB. Proxy data and CAPTCHA solving are billed on top, only when you use them. A stopped session is free, so idle

### Top Q&A
- 2027-01-02 **I bought Tier3 but AppSumo won't let me redeem it. Please check AppSumo!** Thanks to AppSumo's new redeem process it seems they force me to use my AppSumo email instead of the email I would like to use. Should just use a code instead of their overly complicated Appsumo account connection. Please check with them. My email st
  - (no founder reply)
- 2026-12-23 **Do the cloud browsers run from regions that work for marketplace scraping in Brazil?** The "spin one up in seconds" angle is what got me. Sites like the big Latin American marketplaces show different prices and stock by region, so the exit IP matters a lot. If agents can hit those pages from a local-looking IP, that opens real use case
  - founder: Yes! Where the machine runs doesn't decide the exit IP. The proxy does, and you can pick Brazil: - From Tier 3, use the built-in residential proxy with country "BR", and your pages load from a real Brazilian home IP. - On any tier, you can bring your own Brazilian proxy for free. - Set the browser's language to pt-BR and its timezone to America/Sao
- 2026-12-31 **Before I buy got some questions** Hi, I run an e-commerce business and use ChatGPT Plus as my central hub for business automation. I'm interested in Boxline and have a few questions before purchasing. 1. Can Boxline connect directly to ChatGPT Plus through MCP without coding or addit
  - founder: Hi George, thanks for the detailed questions! 1. Boxline has a hosted MCP server: you add one address and sign in, with no coding or hosting. But OpenAI decides which ChatGPT plans can add custom MCP servers, and its help page currently lists Business, Enterprise and Edu, not Plus. Please check that your account offers "Add custom MCP server" befor
- 2026-12-31 **You also developed QuQi? I assume this was needed for your marketing agents?** You also developed QuQi? It looks very promising. I'm split between buying Webclaw and Boxline, but I like that Boxline offers more features and seems to be more open to expanding its product package. I'm going to take the leap and opt for Boxline an
  - founder: Thank you for choosing Boxline! Yes, QuQi is ours too, and it runs on Boxline: when its agents research an article or take a screenshot of a page, they do it through Boxline. So we rely on it every day ourselves, not just sell it. You're right that we're open to expanding it, and what buyers ask for helps decide what comes next. If something is mis
- 2026-12-30 **With persistent browser profiles, do logged-in sessions survive between runs?** Tier 1 is 10 browser hours a month. If an agent logs into a dashboard once, will that session still be there next week, or do I re-login every run? And is there a warning before hours run out mid-task?
  - founder: Yes, logins survive between runs. Create a browser profile, start your session with it and `persist: true`, and log in once. Cookies and local storage are saved while the session runs and again when it stops, so next week's run starts already signed in. Profiles don't expire on our side, and Tier 1 includes 50 of them. The one exception is the site

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 3 | |
| Real limits | 10 | 2 | |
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

_Next: read full Q&A with `python3 qa_fetch.py boxline` then `python3 qa_scan.py boxline`._
