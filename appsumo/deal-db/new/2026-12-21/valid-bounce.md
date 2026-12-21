# Valid Bounce  
https://appsumo.com/products/valid-bounce/

**Why in this batch:** RADAR (labs); price $59.0 -> $29.0; Plus price $53.1 -> $26.1; tiers [['Starter', 59.0], ['Growth', 129.0], ['Pro', 142.0], ['Scale', 213.0], ['Agency', 284.0]] -> [['Basic', 29.0], ['Starter', 59.0], ['Growth', 129.0], ['Pro', 142.0], ['Scale', 213.0], ['Agency', 284.0]]  
**Fetched:** 2026-12-21T06:32:15-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Basic at $29.0 (Plus price on listing: $26.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 6
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-12-15; dates {'start_date': '2026-12-20T04:03:26.957074-06:00', 'end_date': None, 'schema_end_date': '2027-12-21T05:32:14.826365-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Basic** $29.0 (Lifetime Deal): Lifetime credits: 30,000
- **Starter** $59.0 (Lifetime Deal): Lifetime credits: 100,000
- **Growth** $129.0 (Lifetime Deal): Lifetime credits: 220,000
- **Pro** $142.0 (Lifetime Deal): Lifetime credits: 360,000
- **Scale** $213.0 (Lifetime Deal): Lifetime credits: 520,000
- **Agency** $284.0 (Lifetime Deal): Lifetime credits: 700,000

### Pre-fill: overlap and gap
- AppSumo subcategory `email-marketing` -> capability pool `email_sending` (capability-pools.md section 6)
- Owned tools in that pool (capabilities.csv): SendFox [High] License Tier 1 x1; SendFox Tier 1 - Plus Exclusive x1

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/1 entry-tier items are No/0. Key: Lifetime credits: 30,000
- Vendor health: **0** - 0 reviews; founded 2026-12
- Price/budget fit: **4** - Entry $29 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **How does ValidBounce validate an email?** Each unique address is checked through syntax, domain, MX and SMTP/mailbox checks, plus disposable and role-based detection. Results are categorized as Valid, Invalid, Catch-all or Unknown with a clear reason.
- **Do you specialize in AOL and Yahoo email validation?** Yes. ValidBounce has dedicated provider-aware mailbox handling for AOL, Yahoo, Ymail and RocketMail domains, alongside full-list validation for Gmail, Microsoft, custom business domains and other providers.
- **What is a catch-all address and why re-check it?** A catch-all domain accepts mail for any recipient, so a normal check can't confirm whether a specific mailbox exists. The Deep Catch-All Check gives those addresses a 0-100 quality score, grade, signal breakdown and probabilistic verdict.
- **Are my uploaded lists private?** Yes. Files live in per-account private storage, logs contain job ids and counts rather than addresses, working copies are erased after a job, and result files are deleted automatically when your retention period ends.
- **What file types and sizes can I upload?** Upload .txt, .csv, .tsv, .xlsx or .xls lists up to 50 MB per file, with up to 100,000 email records. Duplicate addresses are removed automatically and malformed entries are reported honestly.
- **How do credits work?** Uploads reserve 1 credit per unique email. You are only charged for addresses that returned an answer (Valid, Invalid or Catch-all); Unknown results and duplicates are refunded automatically. Deep Catch-All Checks cost 10 credits per address and only charge for final Valid or Invalid verdicts.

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

_Next: read full Q&A with `python3 qa_fetch.py valid-bounce` then `python3 qa_scan.py valid-bounce`._
