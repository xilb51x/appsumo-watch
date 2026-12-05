# Ellora  
https://appsumo.com/products/ellora/

**Why in this batch:** RADAR (labs); rating None -> 5  
**Fetched:** 2026-12-05T06:31:26-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Starter at $29.0 (Plus price on listing: $26.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 4
- Rating: 5.00 from 1 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 1}; questions 2; buyers 13
- Vendor founded: 2026-09-01; dates {'start_date': '2026-11-20T09:15:39.118824-06:00', 'end_date': None, 'schema_end_date': '2027-12-05T04:44:05.185778-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Starter** $29.0 (Lifetime Deal): Voice profiles: 3; Team members: 1; Words checked per month: 200,000; MCP connectors: 3; Concurrent requests: 1
- **Pro** $49.0 (Lifetime Deal): Voice profiles: 5; Team members: 1; Words checked per month: 300,000; MCP connectors: 5; Concurrent requests: 1
- **Team** $79.0 (Lifetime Deal): Voice profiles: 5; Team members: 5; Words checked per month: 1,000,000; MCP connectors: 10; Concurrent requests: 5
- **Business** $99.0 (Lifetime Deal): Voice profiles: 10; Team members: 10; Words checked per month: 2,000,000; MCP connectors: 20; Concurrent requests: 10

### Pre-fill: overlap and gap
- AppSumo subcategory `ai-writing-copywriting` -> capability pool `ai_writing` (capability-pools.md section 1)
- Owned tools in that pool (capabilities.csv): First Book ai [High] License Tier 4 x1; Followr [High] Code-based x10 -> 10 Codes; NinjaTools [High] License Tier 2 x2; Vocable AI [High] License Tier 3 x1; EmailWritr [Med] Code-based x1 -> 1 Code; HelloScribe [Med] License Tier 2 x1; Video To Blog [Med] License Tier 2 x2; AISEO.ai [Low] Code-based x1; Bramework [Low] License Tier 1 x1; ConversAI [Low] License Tier 2 x1

### Auto-scores (0-5)
- API/webhook/MCP in tier: **5** - Entry tier lists: MCP connectors: 3
- Real limits: **5** - 0/5 entry-tier items are No/0. Key: Voice profiles: 3; Team members: 1; Words checked per month: 200,000; MCP connectors: 3
- Vendor health: **0** - 1 reviews, 5.00 avg; founded 2026-09
- Price/budget fit: **4** - Entry $29 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What does Ellora actually check in a draft?** Four engines read the same draft at once: VoiceDNA checks it against your team's measured voice, AI Editor flags stock AI phrasing and hollow transitions, Narrative checks for contradictions and unearned conclusions, and Editorial holds the draft to a brief written for its format.
- **Which AI apps does Ellora work in?** Ellora runs as a hosted MCP server and works inside Claude, ChatGPT, Cursor, Perplexity, and Grok, so writers keep drafting in whatever LLM app they already use.
- **Is there a free plan?** Yes. Free gives one person every check Ellora runs: one voice profile, all four engines, writing briefs, a dictionary, and review history. No credit card is required to sign up.
- **What's included in the Team plan?** Team adds a voice profile per brand or author, team members with admin control, briefs and a dictionary shared across the team, a team history dashboard, and a 30-minute setup call. Team access is arranged directly by emailing hello@getellora.com.
- **Do I need an API key to connect Ellora?** No. Ellora's MCP server authenticates with OAuth only; there is no API key to paste.
- **How does a voice profile get created?** A team admin creates a voice profile from 2 to 20 samples of the team's own writing using the ellora_profile_create tool, which returns a voice_profile_id used in every later review.

### Top Q&A
- 2026-12-02 **Neat concept?** ...but I'm curious: How do the resulting texts do with Pangram? My audience is very critical of AI use in content so I'd be curious to know if texts reworked with Ellora pass the "human" test via Pangram
  - founder: Good question! Ellora is not designed to bypass AI detectors like Pangram. The goal is different. We have an AI Slop Detector that identifies generic AI patterns and low-quality writing. Ellora also helps align AI-assisted content with your actual brand voice, tone and writing guidelines. The focus is not to make AI content undetectable, but to mak
- 2026-11-23 **Languages** Which languages does Ellora work with?
  - founder: Ellora currently works best with English content. You can also run checks on content in other languages, but voice matching and editorial accuracy may vary. We are working to improve multilingual support.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 5 | |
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

_Next: read full Q&A with `python3 qa_fetch.py ellora` then `python3 qa_scan.py ellora`._
