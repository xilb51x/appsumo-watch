# LiveReview  
https://appsumo.com/products/livereview/

**Why in this batch:** RADAR (labs); rating None -> 5  
**Fetched:** 2026-12-13T21:35:20-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Tier 1 at $59.0 (Plus price on listing: $53.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 4
- Rating: 5.00 from 1 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 1}; questions 0; buyers 1
- Vendor founded: 2020-11-01; dates {'start_date': '2026-12-07T21:06:16.777193-06:00', 'end_date': None, 'schema_end_date': '2027-12-13T20:35:20.431863-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Tier 1** $59.0 (Lifetime Deal): Reviewed LOC per month: 100K; Users: Unlimited; Repositories: Unlimited
- **Tier 2** $119.0 (Lifetime Deal): Reviewed LOC per month: 200K; Users: Unlimited; Repositories: Unlimited
- **Tier 3** $239.0 (Lifetime Deal): Reviewed LOC per month: 400K; Users: Unlimited; Repositories: Unlimited
- **Tier 4** $479.0 (Lifetime Deal): Reviewed LOC per month: 800K; Users: Unlimited; Repositories: Unlimited

### Pre-fill: overlap and gap
- AppSumo subcategory `dev-utilities` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/mcp but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/3 entry-tier items are No/0. Key: Reviewed LOC per month: 100K; Users: Unlimited; Repositories: Unlimited
- Vendor health: **2** - 1 reviews, 5.00 avg; founded 2020-11
- Price/budget fit: **3** - Entry $59 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **How is LiveReview different from CodeRabbit, GitHub Copilot review or Cursor Bugbot?** Most AI reviewers leave comments and stop there. LiveReview scores every pull request for risk, auto-approves the safest 30–50% under your policy, and sends risky changes to a human. It learns from your own production errors through Sentry and New Relic, and ranks each change by blast radius. The ap
- **Why not just ask Claude Code, Cursor or another LLM to review my code?** An LLM gives a different answer each run; LiveReview's score is the same every time.
- **How does pricing work? Am I charged for my whole repository?** Only the lines in the reviewed diff count, and users are unlimited.
- **Which tools and platforms does LiveReview integrate with?** GitHub, GitLab, Bitbucket, Gitea, Azure DevOps, Sentry, NewRelic, Data Dog, git-lrc, VS Code/OpenVSX, Slack, Teams, Discord and MCP.
- **Which AI models does it use? Can I bring my own?** OpenAI, Claude, Gemini, DeepSeek, OpenRouter, local Ollama & 15+ Providers.
- **We already use SonarQube. Do we still need LiveReview?** Yes, the two work together. SonarQube checks code against fixed rules and gives each match a technical severity: the same pattern gets the same weight wherever it appears. LiveReview scores operational and business risk: how far a change reaches (blast radius), whether it touches customer-facing pat

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 2 | |
| Real limits | 10 | 5 | |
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

_Next: read full Q&A with `python3 qa_fetch.py livereview` then `python3 qa_scan.py livereview`._
