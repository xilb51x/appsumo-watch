# Vitals for Mac  
https://appsumo.com/products/vitals-for-mac/

**Why in this batch:** RADAR (labs); rating 5 -> 4.25  
**Fetched:** 2026-12-23T06:32:12-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Mac at $15.0 (Plus price on listing: $13.5)
- Refund window: 60 days; redeem within: 60 days; max stack: 5
- Rating: 4.25 from 4 reviews; distribution {'1': 0, '2': 1, '3': 0, '4': 0, '5': 3}; questions 4; buyers 124
- Vendor founded: 2026-09-24; dates {'start_date': '2026-10-08T10:16:13.769725-05:00', 'end_date': None, 'schema_end_date': '2027-12-23T05:32:11.660857-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Mac** $15.0 (Lifetime Deal): Macs covered: 1
- **2 Macs** $30.0 (Lifetime Deal): Macs covered: 2
- **3 Macs** $45.0 (Lifetime Deal): Macs covered: 3
- **4 Macs** $60.0 (Lifetime Deal): Macs covered: 4
- **5 Macs** $75.0 (Lifetime Deal): Macs covered: 5

### Pre-fill: overlap and gap
- AppSumo subcategory `dev-utilities` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)
- Previously scored theme: personal (Mac activity monitor)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/mcp but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/1 entry-tier items are No/0. Key: Macs covered: 1
- Vendor health: **0** - 4 reviews, 4.25 avg; founded 2026-09
- Price/budget fit: **4** - Entry $15 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **How is Vitals different from Activity Monitor?** Activity Monitor lists processes, about a thousand on a working Mac, and leaves the adding up to you. Vitals lists apps, with every helper added to the app that launched it, and lets you click any process to see who signed it, what started it and what it has used. It adds up to a year of history, no
- **Will it tell me what is making my Mac slow?** Yes. The CPU, memory, energy, disk and network tabs each put the busiest app at the top, and Vitals points out an app that keeps the CPU busy, keeps growing in memory, or hammers the disk. Click the app and everything about it is in one place.
- **What is the Process Inspector?** Click any process in Vitals and its drawer shows the rest: the app it belongs to, its code signature and Team ID, entitlements, parent process and launch agent, full command line, open files, ports and child processes, and the CPU and memory it has used since it started. You can copy it or save it a
- **Can my coding assistant use it?** Yes. Turn on Let AI Assistants Ask Vitals in Settings, then add Claude, Claude Code, Codex, Cursor or any assistant that speaks MCP in one click. An assistant can ask what is running, what is on a port and what the last days looked like, but it cannot quit anything on its own: Vitals asks you first 
- **Is there a command line tool?** Yes. The vitals command shows the whole Mac, the busiest apps, ports, projects, containers, coding agents, AI plan limits, history and any single process, as a table or as JSON. Vitals puts it on your PATH when you turn it on, or install the app and the command together with Homebrew.
- **Is this really lifetime access?** Yes. You pay once and every update is included, with no paid upgrades and no renewal. The Process Inspector, the Agents tab, the CLI and the MCP server all arrived as free updates.

### Top Q&A
- 2026-10-31 **What model Mac?** I'm running an older iMac with the Intel i5 2-core CPU and MacOS 11.7.11. I use Chrome Version 138.0.7204. Will this work on this Mac?
  - founder: Sorry, it won’t. Vitals needs macOS 15 Sequoia or later. It does run on Intel Macs, but not on macOS 11. Apple only offers macOS 15 on iMacs from 2019 onward, so this iMac can’t be updated to it. Chrome doesn’t matter here. Vitals is a Mac app, not a browser extension.
- 2026-10-12 **Pricing ?** It doesn’t make much sense that this AppSumo deal is substantially more expensive than buying direct, eg. a 5 Mac licence here on AppSumo is $75 but only $49 if bought via your website.
  - founder: The pricing has been updated to $15 per Mac now. AppSumo deal is now 20% cheaper.
- 2026-10-10 **Cleanmymac vs Vitals** I am clean my mac user. So vitals is useful for me? And is there any more feature that clean my mac don't Have
  - founder: Yes, it's useful alongside CleanMyMac today, and it will cover more of it soon. Right now, Vitals is the monitor: every app with its memory, CPU, battery, and network, and history up to a year, so you can see what slowed your Mac yesterday. CleanMyMac's menu only shows the top few apps. It also has things CleanMyMac doesn't: browser tabs and extens
- 2026-10-08 **questions** 1. Why is your app half the price on your website? 2. I don't see anywhere where you mention if this tool is privacy compliant and secure. So what are the security access points for this app? Does it get access to your whole Mac environment? What exa
  - founder: 1. The website price was a launch step for a capped number of licenses, and it has sold out. The price on the site is updated now: $15 for the next 50 licenses, then the regular $39. 2. Vitals has no account and no analytics. It reads what your apps are using (CPU, memory, network, disk, battery) to show it to you, keeps a history on your Mac, and 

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
| Price/budget fit | 10 | 4 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py vitals-for-mac` then `python3 qa_scan.py vitals-for-mac`._
