# Buildin  
https://appsumo.com/products/buildin-ai/

**Why in this batch:** end date 2026-12-30T05:59:59Z -> 2027-01-02T05:59:59Z  
**Fetched:** 2026-12-30T06:31:56-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: License Tier 1 at $59.0 (Plus price on listing: $53.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 5
- Rating: 4.29 from 72 reviews; distribution {'1': 7, '2': 2, '3': 5, '4': 7, '5': 51}; questions 270; buyers 1086
- Vendor founded: 2024-10-01; dates {'start_date': '2026-12-30T00:00:00-06:00', 'end_date': '2027-01-01T23:59:59-06:00', 'schema_end_date': None, 'timer_reason': {'reason': 'Plus access ending', 'messaging': {'extra_large': 'Plus access ends in', 'large': 'Plus access ends in', 'medium': 'Plus access ends in', 'small': 'Plus access ends in', 'info_tip': "Plus members, this is your last chance to grab this exclusive deal before it's gone!"}, 'sale_ends_at': None}, 'timer_end_date': None}; ending soon: True
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **License Tier 1** $59.0 (Lifetime Deal): Seat(s): 1; Guests: 100; Days page history: 30; Storage: 100 GB; AI credits: 500; Custom domains: No; BYOK: No
- **License Tier 2** $149.0 (Lifetime Deal): Seat(s): 3; Guests: 1,000; Days page history: 180; Storage: 250 GB; AI credits: 500; Custom domains: No; BYOK: No
- **License Tier 3** $319.0 (Lifetime Deal): Seat(s): 6; Guests: 2,500; Days page history: 180; Storage: 500 GB; AI credits: 500; Custom domains: Yes; BYOK: Yes
- **License Tier 4** $479.0 (Lifetime Deal): Seat(s): 10; Guests: 5,000; Days page history: 180; Storage: 750 GB; AI credits: 500; Custom domains: Yes; BYOK: Yes
- **License Tier 5** $809.0 (Lifetime Deal): Seat(s): 20; Guests: 10,000; Days page history: 180; Storage: 1 TB; AI credits: 500; Custom domains: Yes; BYOK: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `project-management` -> capability pool `project_mgmt` (capability-pools.md section 19)
- Owned tools in that pool (capabilities.csv): Nifty [High] Code-based x1 -> 1 Code

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/mcp/make but the entry-tier list does not confirm it (unverified)
- Real limits: **4** - 2/7 entry-tier items are No/0. Key: Seat(s): 1; Guests: 100; Days page history: 30; Storage: 100 GB
- Vendor health: **2** - 72 reviews, 4.29 avg; founded 2024-10
- Price/budget fit: **3** - Entry $59 vs ~$100 November discretionary (no business tool budget); refund 60 days
- Unanswered top questions: 3

> AppSumo review summary: Customers appreciate Buildin, praising its seamless integration of idea exploration through mind maps, document creation, project management, and content monetization, all within a user-friendly AI workspace that syncs effortlessly across devices. The clean interface and responsive support team are also highlighted as major positives. However, some users note minor drawbacks like occasional performance lags and limited template options. Overall, Buildin is a promising tool that stands out in the productivity space. With a 60-day money-back guarantee, it's worth giving a try for anyone looking to streamline their workflow!

### FAQ (first 6)
- **What features does Buildin offer?** Buildin is an all-in-one AI workspace that includes docs, notes, tasks, wikis, mind maps, databases, and more. It supports real-time collaboration, AI agents for content generation and workspace tasks, and seamless synchronization across devices.
- **How can I migrate my data from Notion or Evernote to Buildin?** Buildin supports migration from Notion through API-level integration, preserving databases and relations. You can also import Evernote notes in ENEX (.enex) format, along with CSV, HTML, and DOCX files.
- **What AI capabilities are integrated into Buildin?** Buildin combines AI writing, summarization, translation, document analysis, and workspace Q&A with AI agents that create and edit pages, build databases, and update records. Agents can also generate slides, web pages, images, and videos, and use marketplace skills and MCP-connected tools. You can ch
- **Is Buildin compatible with multiple platforms?** Yes, Buildin is designed for cross-platform synchronization, allowing access to your workspace across desktop, mobile, and web with real-time synchronization.
- **Does Buildin support third-party integrations?** Yes. Buildin supports embedded tools such as Figma and Canva, as well as API, MCP, and CLI access. You can connect external tools to Buildin Agent through MCP, or let external agents such as Claude Code and Codex read and edit authorized pages and databases through Buildin’s MCP service or CLI.
- **What templates are available in Buildin?** Buildin offers a variety of templates, including those for daily time blocking, mind mapping, job applications tracking, legal memos, and work logs, to streamline workflows and enhance productivity.

### Top Q&A
- 2026-12-30 **Hi Gavin, thanks for clarifying that BYOK is API-key based today. I wanted to share a friendly suggestion,** because this would completely change the decision for me. With Rerun, I can authorize my Claude or ChatGPT subscription through a login link, and their agents then work using that subscription instead of an API key. Is something similar on your roadm
  - (no founder reply)
- 2026-12-30 **File size upload Limit?** What is the maximum file size allowed per upload? Does the limit vary by file type or plan?
  - (no founder reply)
- 2026-12-27 **On Plus Tier 1, do MCP calls use the 500 credits? What are the MCP limits?** Tier 1 lists MCP and 500 one-time credits. Do reads and writes from an external AI (like Claude) consume credits? What happens when they run out, and are there rate or page-size limits?
  - founder: MCP does not use credits. For example, when connecting Claude or Codex via MCP, neither reads nor writes will consume Buildin's AI credits—what gets consumed is your credits in Claude and Codex.
- 2026-12-27 **Can I export a full workspace to Markdown, including mind maps and whiteboards?** Exporting a single page works, but mind maps and whiteboards come out only as indented text. Is full-workspace export available on Plus Tier 1, and in which formats? I want to be sure I can leave with my data
  - founder: Currently, pages and subpages can be exported as Markdown. We will support full-workspace export in a future iteration.
- 2026-12-28 **Can you put in the privacy policy that my content is never used for ads or AI training?** Gavin replied here that user content is never used for advertising or AI training, including data from MCP and AI agents. The published privacy policy still seems to allow advertising and to "inform algorithms". Will the policy be updated, or is ther
  - (no founder reply)

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 2 | |
| Real limits | 10 | 4 | |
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

_Next: read full Q&A with `python3 qa_fetch.py buildin-ai` then `python3 qa_scan.py buildin-ai`._
