# tyrosec  
https://appsumo.com/products/tyrosec/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-10T12:12:49-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Standard (1 server) at $59.0 (Plus price on listing: $53.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 2
- Rating: 5.00 from 1 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 1}; questions 3; buyers 3
- Vendor founded: 2026-08-01; dates {'start_date': '2026-12-07T10:58:44.953173-06:00', 'end_date': None, 'schema_end_date': '2027-12-10T11:12:49.032721-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Standard (1 server)** $59.0 (Lifetime Deal): Servers: 1; Active defense: No; AI alert triage: No; History retention: 30 days
- **Pro (2 servers)** $99.0 (Lifetime Deal): Servers: 2; Active defense: Yes; AI alert triage: Yes; History retention: 90 days

### Pre-fill: overlap and gap
- AppSumo subcategory `wordpress` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions webhook but the entry-tier list does not confirm it (unverified)
- Real limits: **3** - 2/4 entry-tier items are No/0. Key: Servers: 1; Active defense: No; AI alert triage: No; History retention: 30 days
- Vendor health: **0** - 1 reviews, 5.00 avg; founded 2026-08
- Price/budget fit: **3** - Entry $59 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Who is tyrosec for?** Agencies, hosting providers, freelancers and shop operators who manage their own or clients' Linux servers, typically running WordPress, Shopware, Magento, Laravel, Nextcloud or similar applications. No dedicated security team is required since tyrosec explains every alert in plain language.
- **How much load does the agent create?** Very little. Across all monitored servers the agent uses a median of 37 MB of memory and roughly 0.75% of one core on a typical 4-core web server, since it relies on kernel event interfaces instead of constant scanning.
- **Are my files transferred to tyrosec?** Changed text files are transferred for diffing, encrypted and stored with a per-customer key. Passwords, keys and tokens in config files are masked on the server first, and anything you don't want monitored can be excluded by rule.
- **What does the lifetime deal include?** One payment, no subscription: Standard covers 1 server, Pro covers 2 servers, for the lifetime of tyrosec. All future updates and features of your tier are included.
- **Can tyrosec act on my server by itself?** Only if you allow it. Every measure starts off; you enable it locally on the server and allow it per server in the control center. Automatic action is limited to IP blocking, webshell quarantine and the execution guard, and only if you turn that on. Restore, rollback, process-hold and isolation are 
- **Is there a mobile app?** Yes, the tyrosec app for Android lets you see attack attempts per server, approve SSH logins, get notifications for critical attacks and measures, and undo a block directly from your phone.

### Top Q&A
- 2026-12-07 **Looks interesting** but can we get "unlimited servers" for Tier 3 please?
  - founder: Thanks for the interest! An unlimited tier isn't planned for now – but licenses stack, so you can combine tiers to get more servers in one dashboard. If there's enough demand for a larger tier, we'll look at it.
- 2026-12-08 **if I have 3 servers** can I purchase 1 more and attach to my 1 dashboard on top of tier 2?
  - founder: Yes! Licenses stack on the same account: Tier 2 gives you 2 servers, and an additional Standard license adds 1 more – so 3 servers in one dashboard. Just make sure you're logged in to your existing tyrosec account when you redeem the second license on AppSumo; it's then added to that account automatically and your server limit goes up.
- 2026-12-08 **tyrosec security features** do Tyrosec is builded specifically for Wordpress or can use to protect other overall servers also?
  - founder: Hi! tyrosec is not WordPress-only – it protects the whole Linux server. The agent runs on any Linux server with systemd (x86_64 and ARM64) and watches files, processes, logins, network connections and the web server's access logs, no matter what runs on it. WordPress is one of many applications it understands in more detail (plugins, versions, vuln

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 2 | |
| Real limits | 10 | 3 | |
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

_Next: read full Q&A with `python3 qa_fetch.py tyrosec` then `python3 qa_scan.py tyrosec`._
