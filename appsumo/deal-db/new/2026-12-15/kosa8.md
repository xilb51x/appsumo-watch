# kosa8  
https://appsumo.com/products/kosa8/

**Why in this batch:** RADAR (labs); rating None -> 5  
**Fetched:** 2026-12-15T03:50:43-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 4
- Rating: 5.00 from 1 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 1}; questions 6; buyers 34
- Vendor founded: 2026-07-01; dates {'start_date': '2026-12-07T11:52:15.082163-06:00', 'end_date': None, 'schema_end_date': '2027-12-15T02:50:32.598763-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $49.0 (Lifetime Deal): Sandbox-hours a month: 30; Running at once: 5; Largest sandbox: 2 vCPU/4GB; Persistent sandboxes: 1; Snapshots kept: 5
- **2 Codes** $98.0 (Lifetime Deal): Sandbox-hours a month: 60; Running at once: 10; Largest sandbox: 2 vCPU/4GB; Persistent sandboxes: 2; Snapshots kept: 10
- **3 Codes** $147.0 (Lifetime Deal): Sandbox-hours a month: 100; Running at once: 15; Largest sandbox: 4 vCPU/8GB; Persistent sandboxes: 3; Snapshots kept: 25
- **4 Codes** $196.0 (Lifetime Deal): Sandbox-hours a month: 150; Running at once: 25; Largest sandbox: 4 vCPU/8GB; Persistent sandboxes: 5; Snapshots kept: 50

### Pre-fill: overlap and gap
- AppSumo subcategory `dev-utilities` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/mcp but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/5 entry-tier items are No/0. Key: Sandbox-hours a month: 30; Running at once: 5; Largest sandbox: 2 vCPU/4GB; Persistent sandboxes: 1
- Vendor health: **0** - 1 reviews, 5.00 avg; founded 2026-07
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Why not just run my agent in Docker or a devcontainer?** A container shares your computer's kernel, so one kernel bug or careless mount puts the agent on your host. kosa8 gives each agent a microVM with its own kernel, disk, and network, while keeping the Docker CLI and Compose working.
- **Can I run Claude Code with --dangerously-skip-permissions safely?** Yes, that is what kosa8 is built for. With prompts off, the agent can do anything inside its VM and nothing outside it: only the folder you share, only the network you allow.
- **If the agent runs rm -rf, what do I lose?** Inside the sandbox, nothing you cannot get back: snapshot the running machine and restore it in under a second. A folder shared from your computer is writable unless you add :ro.
- **Can the agent still steal my API keys?** Not brokered ones. The key stays with the egress broker on the host; the sandbox holds a placeholder that is worthless elsewhere.
- **Does my code leave my machine?** Not on your own computer or servers: code, files, prompts, and audit logs stay there with no telemetry. On kosa8 Cloud, sandboxes run on kosa8's hosts by design.
- **Is this really lifetime access?** Yes. You pay once and keep your code's monthly sandbox-hours and limits for life, including future updates to those features.

### Top Q&A
- 2026-12-14 **outage?** Hi Dhruvit, I've purchased your four-code AppSumo lifetime plan and successfully integrated Claude Code and Codex. However, both agents are currently unable to create network-isolated sandboxes. Only cf-auto is available, and us-ash1 reports no activ
  - founder: it's resolved
- 2026-12-13 **Hi, could you please clarify the following before I purchase?** Do the monthly sandbox-hour limits apply only to Kosa8 Cloud, or is runtime also restricted when self-hosting on a dedicated server? Does Codex support native ChatGPT subscription authentication, or is a separately billed API key required? Which regu
  - founder: Hi, thanks for asking before you buy. 1. Sandbox-hour limits. The monthly sandbox-hours count only kosa8 Cloud usage, meaning sandboxes on kosa8's servers. When you run kosa8 on your own machine or a dedicated server (the kosa8 CLI or desktop app plus its daemon), those sandboxes don't use your Cloud hours. There's no monthly runtime limit on your 
- 2026-12-11 **stack more codes?** Hello, how do I stack more than 4 codes? if its not possible, can I create multiple accounts?
  - founder: yeah, please create multple accounts ..that would be great approach
- 2026-12-11 **How are sandbox-hours counted?** Hi kosa8 team, is a sandbox-hour just the time a sandbox is running, or do bigger sandboxes (4 vCPU/8GB) and sleeping sandboxes use hours differently? I'd like to know how far 30 hours a month would actually go before I buy.
  - founder: sleeping sandboxes hours does not count ...in sandbox time
- 2026-12-10 **just bought it** redeeming is not possible, in the discount code, you cannot put it in, and you cannot go to your billing or dashboard before you start Pro for $1 and sign up with your credit card. Pretty bad experience so far. Please fix that.
  - founder: Sorry about that, and thanks for flagging it. It's fixed: sign in at app.kosa8.com, click "Have a code?" on the plan page, paste your AppSumo code and hit Apply. You'll go straight into kosa8, no card needed. Codes stack, so you can add more to the same account to move up a tier.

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
| Price/budget fit | 10 | 3 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py kosa8` then `python3 qa_scan.py kosa8`._
