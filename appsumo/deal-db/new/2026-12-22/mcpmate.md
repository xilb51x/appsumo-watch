# MCPMate  
https://appsumo.com/products/mcpmate/

**Why in this batch:** RADAR (labs); price $39.0 -> $59.0; Plus price $35.1 -> $53.1; tiers [['1 Code', 39.0], ['2 Codes', 78.0], ['3 Codes', 117.0]] -> [['1 Code', 59.0], ['2 Codes', 118.0], ['3 Codes', 177.0]]  
**Fetched:** 2026-12-22T06:31:56-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $59.0 (Plus price on listing: $53.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 5; buyers 7
- Vendor founded: 2026-09-01; dates {'start_date': '2026-11-24T04:00:21.362627-06:00', 'end_date': None, 'schema_end_date': '2027-12-22T05:31:55.788852-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $59.0 (Lifetime Deal): Sites: 1
- **2 Codes** $118.0 (Lifetime Deal): Sites: 5
- **3 Codes** $177.0 (Lifetime Deal): Sites: Unlimited

### Pre-fill: overlap and gap
- AppSumo subcategory `website-builders` -> capability pool `landing_pages` (capability-pools.md section 14)
- Owned tools in that pool (capabilities.csv): FlexiFunnels [High] License Tier 4 x1; Pagemaker [High] License Tier 3 x1; Claritee [Low] Code-based x1 -> 1 Code; AI SiteForger [unrated] Tier 4 (4 codes)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/mcp/make but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/1 entry-tier items are No/0. Key: Sites: 1
- Vendor health: **0** - 0 reviews; founded 2026-09
- Price/budget fit: **3** - Entry $59 vs ~$100 November discretionary (no business tool budget); refund 60 days
- Unanswered top questions: 1

### FAQ (first 6)
- **Can the AI publish or delete things?** Not with MCPMate's own tools. Its work is saved as drafts, and removals go to the trash. Actions from other plugins that you turn on follow their plugin's rules.
- **Can I limit what each app can do?** Yes. Give each app full, read-only or custom access, turn individual tools on or off for everyone, and pause all apps at once.
- **Can I let an AI look but not touch?** Read mode makes every connected AI app read-only at once, whatever its access level. Write tools are hidden, write requests are refused, and pending approvals cannot be approved while it is on.
- **Can I undo what the AI did?** MCPMate keeps a before and after copy of each change. Theme publishes can be undone with one approved rollback, and anything removed is in WordPress's trash. There isn't a one-click restore for other changes yet.
- **Is there a MCPMate server or account?** No. Your AI app connects to your own site's address, and you approve it in wp-admin.
- **What happens if I uninstall?** By default, removing the plugin deletes MCPMate's data (connections, logs, settings), though you can change that in Settings. Theme backups and draft copies stay on disk.

### Top Q&A
- 2026-12-03 **ChatGGPT and other Qs** Have you now successfully tested MCPMate end-to-end with ChatGPT Plus, Pro and Business, including write operations? Can we manage multiple WordPress websites from a single MCP connection or central dashboard, rather than registering each site separa
  - founder: ChatGPT testing. No successful end-to-end run is documented for ChatGPT Plus, Pro, or Business, including writes. MCPMate’s lab tests verified reads and writes through Claude Code and an MCP SDK client. Among the three ChatGPT plans, OpenAI documents custom MCP writes for Business, read and fetch access for Pro, and does not list Plus for custom MC
- 2026-12-03 **Security and Compability** Has MCPMate undergone an independent security audit or penetration test? Is there a public GitHub repository or WordPress.org listing? Do you support GreenShift, Dokan, Listeo, Listdom, WorkScout, WPSubscription, CourseGlade, FluentCRM, WPeMatico and
  - (no founder reply)
- 2026-11-30 **Can talk to my API of exercises and populate Custom Types in WP?** 
  - founder: Yes. MCPMate Pro can trigger an import from your exercise API into a WordPress custom post type through a custom WordPress ability. The built-in create_post and update_post tools only support standard posts and pages. Pro’s ACF and JetEngine integrations can fill supported custom fields on an existing exercise entry. * Import on demand from chat. A
- 2026-11-28 **q** Can I give it a post, and it will upload it to posts? And, for example, let's say someone has a carousel on their homepage (Elementor's Nested Carousel widget, powered by Swiper.js). Can this then update the carousel with the posted blog post and cha
  - founder: Yes, MCPMate can create a blog post through its post tools. It can also make a new Elementor post or edit an existing Elementor draft.
- 2026-11-25 **Elementor V3 and V4 support?** Do you have plans or coverage for either?
  - founder: Yes. MCPMate Pro supports both Elementor V3 and V4, including pages that mix classic V3 widgets with V4 Atomic Elements. Enable the tools under MCPMate → Tools → Integrations → Elementor.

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

_Next: read full Q&A with `python3 qa_fetch.py mcpmate` then `python3 qa_scan.py mcpmate`._
