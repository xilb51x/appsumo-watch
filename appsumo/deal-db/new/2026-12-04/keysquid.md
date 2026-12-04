# Keysquid  
https://appsumo.com/products/keysquid/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-04T06:31:31-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Starter at $200.0 (Plus price on listing: $180.0)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-11-01; dates {'start_date': '2026-12-03T07:58:58.062608-06:00', 'end_date': None, 'schema_end_date': '2027-12-04T05:00:42.987157-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Starter** $200.0 (Lifetime Deal): Projects: 1; Secrets: 10; Automatic key rotation: Daily; Password manager items: 500; Point-in-time recovery: 30 days
- **Pro** $400.0 (Lifetime Deal): Projects: 5; Secrets: 50; Automatic key rotation: Hourly; Password manager items: Unlimited; Point-in-time recovery: 90 days
- **Unlimited** $800.0 (Lifetime Deal): Projects: Unlimited; Secrets: Unlimited; Automatic key rotation: Every 15 min; Password manager items: Unlimited; Point-in-time recovery: 1 year

### Pre-fill: overlap and gap
- AppSumo subcategory `password-management` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/mcp but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/5 entry-tier items are No/0. Key: Projects: 1; Secrets: 10; Automatic key rotation: Daily; Password manager items: 500
- Vendor health: **0** - 0 reviews; founded 2026-11
- Price/budget fit: **0** - Entry $200 vs ~$100 November discretionary (no business tool budget); refund 60 days — over budget

### FAQ (first 6)
- **Can Keysquid see my secrets?** No. Secrets are encrypted in your browser before they reach us, and only the agent you run on your own server or laptop holds the key to decrypt them. We store encrypted blobs we can't read.
- **Which providers can it rotate?** 40+ providers including OpenAI, Anthropic, Stripe, AWS, GitHub, Resend, Twilio and Postgres databases. New keys are synced to platforms like Vercel, Railway and GitHub Actions. For anything else you get rotation reminders.
- **How is this different from Doppler, Infisical or 1Password?** Keysquid is zero-knowledge by design and actually rotates keys at the provider for you, not just stores them. Changes need your passkey approval, and it includes a team password manager, leak scanning and spend caps on AI keys.
- **Does it work with AI coding agents?** Yes. Agent Vault and the MCP server let Claude Code, Cursor and other agents use your keys without the raw values ever entering the chat or the agent's context.
- **Are team members limited?** No. Every tier includes unlimited team members and machine identities. Tiers differ by projects, secrets, rotation speed and advanced features.
- **What happens if Keysquid goes down?** Your apps keep running: synced secrets already live on your platforms, and your agent can keep a nightly encrypted backup in your own S3, GCS, R2 or Azure bucket.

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
| Price/budget fit | 10 | 0 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py keysquid` then `python3 qa_scan.py keysquid`._
