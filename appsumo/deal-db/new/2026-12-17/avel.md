# Avel  
https://appsumo.com/products/avel/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-17T06:31:33-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Tier 1 at $99.0 (Plus price on listing: $89.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 2
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-08-08; dates {'start_date': '2026-12-17T04:55:29.339368-06:00', 'end_date': None, 'schema_end_date': '2027-12-17T05:31:32.877172-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Tier 1** $99.0 (Lifetime Deal): Credits per month: 50,000
- **Tier 2** $198.0 (Lifetime Deal): Credits per month: 100,000

### Pre-fill: overlap and gap
- AppSumo subcategory `email-marketing` -> capability pool `email_sending` (capability-pools.md section 6)
- Owned tools in that pool (capabilities.csv): SendFox [High] License Tier 1 x1; SendFox Tier 1 - Plus Exclusive x1

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/mcp/webhook but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/1 entry-tier items are No/0. Key: Credits per month: 50,000
- Vendor health: **0** - 0 reviews; founded 2026-08
- Price/budget fit: **2** - Entry $99 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Does a check send the mail?** No. Avel only tells you whether the mailbox can receive mail, and you still send the campaign from listmonk or your own tool.
- **Who ends up in my audience?** Addresses that can receive mail, plus catch-all addresses unless the provider said no. Explicit no results stay out of the audience but remain in your history.
- **How do I verify a large list?** Upload a CSV up to 20 MB or paste up to 10,000 addresses at a time, then click Start. You can pause, resume, or stop the list while it runs.
- **Can I use Avel from my own app?** Yes. Call the REST API with an API key, or connect an AI agent through the MCP endpoint.
- **Which tools does Avel connect to?** Avel pushes people to listmonk and can post each new audience member to any webhook URL.
- **Can I stack codes?** Yes, up to 2 codes. Redeem the second code in Settings, then Billing, and your account moves to the higher tier at once.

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
| Price/budget fit | 10 | 2 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py avel` then `python3 qa_scan.py avel`._
