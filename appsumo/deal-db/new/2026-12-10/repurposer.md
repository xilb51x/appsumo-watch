# Repurposer  
https://appsumo.com/products/repurposer/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-10T12:12:07-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 4
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-01-01; dates {'start_date': '2026-12-09T13:48:55.924598-06:00', 'end_date': None, 'schema_end_date': '2027-12-10T11:12:06.682231-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $49.0 (Lifetime Deal): AI actions/month: 5; Video clip minutes: 3; Scheduled posts: 3/mo; Premium AI videos: 0; AI images/month: 0; Team members: 1; API access: No
- **2 Codes** $98.0 (Lifetime Deal): AI actions/month: 500; Video clip minutes: 300; Scheduled posts: Unlimited; Premium AI videos: 8; AI images/month: 50; Team members: 1; API access: Yes
- **3 Codes** $147.0 (Lifetime Deal): AI actions/month: 2,000; Video clip minutes: 1,200; Scheduled posts: Unlimited; Premium AI videos: 20; AI images/month: 200; Team members: 1; API access: Yes
- **4 Codes** $196.0 (Lifetime Deal): AI actions/month: Unlimited; Video clip minutes: Unlimited; Scheduled posts: Unlimited; Premium AI videos: 40; AI images/month: 500; Team members: 5; API access: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `ai-writing-copywriting` -> capability pool `ai_writing` (capability-pools.md section 1)
- Owned tools in that pool (capabilities.csv): First Book ai [High] License Tier 4 x1; Followr [High] Code-based x10 -> 10 Codes; NinjaTools [High] License Tier 2 x2; Vocable AI [High] License Tier 3 x1; EmailWritr [Med] Code-based x1 -> 1 Code; HelloScribe [Med] License Tier 2 x1; Video To Blog [Med] License Tier 2 x2; AISEO.ai [Low] Code-based x1; Bramework [Low] License Tier 1 x1; ConversAI [Low] License Tier 2 x1

### Auto-scores (0-5)
- API/webhook/MCP in tier: **1** - Entry tier says: API access: No
- Real limits: **3** - 3/7 entry-tier items are No/0. Key: AI actions/month: 5; Video clip minutes: 3; Scheduled posts: 3/mo; Premium AI videos: 0
- Vendor health: **0** - 0 reviews; founded 2026-01
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Is there really a free plan?** Yes. The free plan stays free forever, no credit card required to sign up. You only pay if you want higher limits or premium features like the AI video clipper.
- **Where does my content go? Is it used to train AI?** Your content is processed by Repurposer's own self-hosted AI model running on its own GPUs in Germany. It is never sent to OpenAI, Anthropic, Google, or any third-party AI provider, and it is never used to train any model.
- **How many platforms and languages are supported?** 12 social platforms and 65 languages, including full right-to-left support for Arabic, Hebrew, Persian, and Urdu. Posts are tailored per platform, not just copy-pasted.
- **Can I cancel anytime?** Yes. Subscriptions are month-to-month or annual, cancel any time from your billing page. No phone calls, no retention pop-ups. Payments are processed by Stripe.
- **How do I sign in?** Email and password, or one-click sign-in with Google. Passwords are hashed with bcrypt and never stored in plain text.
- **Do you support video and audio?** Yes. Upload audio for transcription and translation, or upload video for the AI clipper which finds viral moments and removes filler words automatically.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 1 | |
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

_Next: read full Q&A with `python3 qa_fetch.py repurposer` then `python3 qa_scan.py repurposer`._
