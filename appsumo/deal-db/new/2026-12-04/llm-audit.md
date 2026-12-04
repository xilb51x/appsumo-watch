# LLM Audit  
https://appsumo.com/products/llm-audit/

**Why in this batch:** RADAR (labs); rating None -> 5  
**Fetched:** 2026-12-04T14:50:44-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Starter at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: 5.00 from 1 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 1}; questions 0; buyers 0
- Vendor founded: 2025-08-01; dates {'start_date': '2026-12-02T07:00:53.350928-06:00', 'end_date': None, 'schema_end_date': '2027-12-04T13:50:44.344647-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Starter** $49.0 (Lifetime Deal): Prompt Tracking: 10; Audit Pages: 10; Prompt History: 4 Weeks; 3 Competitors Comparison: No; Dedicated Support: No; White Label Reporting: —; Custom Prompt Limits: —
- **Pro** $89.0 (Lifetime Deal): Prompt Tracking: 30; Audit Pages: 50; Prompt History: 12 Weeks; 3 Competitors Comparison: Yes; Dedicated Support: No; White Label Reporting: —; Custom Prompt Limits: —
- **Agency** $199.0 (Lifetime Deal): Prompt Tracking: 100; Audit Pages: 200; Prompt History: 20 Weeks; 3 Competitors Comparison: Yes; Dedicated Support: Yes; White Label Reporting: Available as paid add-ons; Custom Prompt Limits: Available as paid add-ons

### Pre-fill: overlap and gap
- AppSumo subcategory `geo-ai-search-optimization` -> capability pool `seo_keywords` (capability-pools.md section 10)
- Owned tools in that pool (capabilities.csv): Vocable AI [High] License Tier 3 x1; WriterZen [Med] Code-based x1 -> 1 Code; Backlink Repository [Low] Code-based x1; ContextMinds [Low] Code-based x1 -> 1 Code; GetGenie [Low] License Tier 3 x1; Textfocus [Low] Code-based x1 -> Plan 1; VidTechy [Low] License Tier 1 x1; brainer.ceo [Med] Tier 4 (Growth) x1

### Auto-scores (0-5)
- API/webhook/MCP in tier: **0** - No API, webhook or MCP mentioned for this deal
- Real limits: **4** - 2/7 entry-tier items are No/0. Key: Prompt Tracking: 10; Audit Pages: 10; Prompt History: 4 Weeks; 3 Competitors Comparison: No
- Vendor health: **0** - 1 reviews, 5.00 avg; founded 2025-08
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What is AI visibility?** AI visibility is how often and how well a brand is mentioned or cited in AI-generated answers from tools like ChatGPT, Perplexity, Gemini, and Claude.
- **How do I check if ChatGPT mentions my brand?** LLM Audit monitors a library of prompts (or custom ones you add) and tracks every time ChatGPT and other LLMs mention or skip your brand, archiving the full response.
- **Why isn't my brand showing up in ChatGPT or Perplexity answers?** It's often due to site structure, schema, or content clarity issues that stop AI crawlers from reading and citing your site properly. LLM Audit's AI Readiness Website Audit scores these factors and gives a prioritized fix list.
- **How do I improve brand visibility in AI search engines?** Run an AI readiness audit to fix crawlability and schema issues, then monitor prompts weekly to track citation rate changes as you optimize.
- **How is AI visibility different from SEO?** SEO focuses on ranking in traditional search results, while AI visibility tracks whether and how your brand is cited directly inside AI-generated answers, a different discovery channel entirely.
- **How do I know if AI bots are actually crawling my website?** LLM Audit provides AI bot and crawl data as part of its analytics, so you can see which AI crawlers are hitting your site.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 0 | |
| Real limits | 10 | 4 | |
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

_Next: read full Q&A with `python3 qa_fetch.py llm-audit` then `python3 qa_scan.py llm-audit`._
