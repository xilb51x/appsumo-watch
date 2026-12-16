# Adversaria  
https://appsumo.com/products/adversaria/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-16T15:23:46-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Solo at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 4
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-01-01; dates {'start_date': '2026-12-16T11:32:35.873116-06:00', 'end_date': None, 'schema_end_date': '2027-12-16T14:23:46.251633-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Solo** $49.0 (Lifetime Deal): Verified websites: 3; Team seats: 1; Scans per workspace: 30; Pages + JS resources: 25; Scheduled scans: Weekly; Targeted verification run: 100; White-label reports: No; REST API and webhooks: No; Scan history retention: 12 months
- **Studio** $119.0 (Lifetime Deal): Verified websites: 10; Team seats: 3; Scans per workspace: 100; Pages + JS resources: 50; Scheduled scans: Weekly; Targeted verification run: 100; White-label reports: Yes; REST API and webhooks: No; Scan history retention: 12 months
- **Agency** $229.0 (Lifetime Deal): Verified websites: 25; Team seats: 10; Scans per workspace: 250; Pages + JS resources: 100; Scheduled scans: Weekly; Targeted verification run: 100; White-label reports: Yes; REST API and webhooks: Yes; Scan history retention: 12 months
- **Agency scale** $349.0 (Lifetime Deal): Verified websites: 50; Team seats: Unlimited; Scans per workspace: 500; Pages + JS resources: 200; Scheduled scans: Daily; Targeted verification run: 100; White-label reports: Yes; REST API and webhooks: Yes; Scan history retention: 12 months

### Pre-fill: overlap and gap
- AppSumo subcategory `dev-utilities` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **1** - Entry tier says: REST API and webhooks: No
- Real limits: **4** - 2/9 entry-tier items are No/0. Key: Verified websites: 3; Team seats: 1; Scans per workspace: 30; Pages + JS resources: 25
- Vendor health: **0** - 0 reviews; founded 2026-01
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Is this an automated penetration test?** No. Adversaria runs ownership-verified, read-only scans and two bounded exposure probes. It does not exploit vulnerabilities, change your site or replace a manual penetration test.
- **Why do I need to verify my domain?** Verification prevents customers from pointing the scanner at third-party sites. Add one DNS TXT record or upload the well-known verification file shown in your dashboard before scanning.
- **Which website builders and stacks does it support?** The security checks work on public HTTPS sites. Stack signals recognize common AI-builder and hosting setups including Lovable, Bolt, v0, Replit, Bubble, Base44, Next.js, Vite, Supabase and Firebase when evidence is present.
- **Are public Supabase and Firebase keys treated as vulnerabilities?** Not by themselves. Supabase anon keys and Firebase web configuration are public by design, so Adversaria records them as stack signals unless it finds a separate concrete issue such as an exposed service-role credential.
- **What happens when I reach my scan or site limit?** Your existing findings, history and exports remain available. Monthly scan quotas reset on the first day of each month at 00:00 UTC; unused scans do not roll over. You can wait for the reset or upgrade for more capacity. Reaching a quota never creates an automatic charge.
- **Can I export findings and client reports?** Yes. Every tier includes JSON, CSV and printable reports, and Studio and above can use white-label branding.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 1 | |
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

_Next: read full Q&A with `python3 qa_fetch.py adversaria` then `python3 qa_scan.py adversaria`._
