# DomScan  
https://appsumo.com/products/domscan/

**Why in this batch:** end date 2027-01-01T18:00:00Z -> 2027-01-05T05:59:59Z  
**Fetched:** 2027-01-02T06:31:36-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Tier 1 at $39.0 (Plus price on listing: $35.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 5
- Rating: 4.91 from 69 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 6, '5': 63}; questions 14; buyers 300
- Vendor founded: 2025-06-10; dates {'start_date': '2027-01-01T12:00:01-06:00', 'end_date': '2027-01-04T23:59:59-06:00', 'schema_end_date': None, 'timer_reason': {'reason': 'Plus access ending', 'messaging': {'extra_large': 'Plus access ends in', 'large': 'Plus access ends in', 'medium': 'Plus access ends in', 'small': 'Plus access ends in', 'info_tip': "Plus members, this is your last chance to grab this exclusive deal before it's gone!"}, 'sale_ends_at': None}, 'timer_end_date': None}; ending soon: True
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Tier 1** $39.0 (Lifetime Deal): Credits per month: 10,000; All public endpoints (domain, DNS, WHOIS, brand, website, email, IP, and security intelligence, etc): Yes; MCP integration: Yes; Web Data: Yes; DNS & Infrastructure: Yes; Security & Trust: Yes; Identity & Verification: Yes; Monitoring & Automation: Yes
- **Tier 2** $99.0 (Lifetime Deal): Credits per month: 30,000; All public endpoints (domain, DNS, WHOIS, brand, website, email, IP, and security intelligence, etc): Yes; MCP integration: Yes; Web Data: Yes; DNS & Infrastructure: Yes; Security & Trust: Yes; Identity & Verification: Yes; Monitoring & Automation: Yes
- **Tier 3** $249.0 (Lifetime Deal): Credits per month: 100,000; All public endpoints (domain, DNS, WHOIS, brand, website, email, IP, and security intelligence, etc): Yes; MCP integration: Yes; Web Data: Yes; DNS & Infrastructure: Yes; Security & Trust: Yes; Identity & Verification: Yes; Monitoring & Automation: Yes
- **Tier 4** $499.0 (Lifetime Deal): Credits per month: 250,000; All public endpoints (domain, DNS, WHOIS, brand, website, email, IP, and security intelligence, etc): Yes; MCP integration: Yes; Web Data: Yes; DNS & Infrastructure: Yes; Security & Trust: Yes; Identity & Verification: Yes; Monitoring & Automation: Yes
- **Tier 5** $999.0 (Lifetime Deal): Credits per month: 600,000; All public endpoints (domain, DNS, WHOIS, brand, website, email, IP, and security intelligence, etc): Yes; MCP integration: Yes; Web Data: Yes; DNS & Infrastructure: Yes; Security & Trust: Yes; Identity & Verification: Yes; Monitoring & Automation: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `web-scraping` -> capability pool `scraping_data` (capability-pools.md section 8)
- Owned tools in that pool (capabilities.csv): BrowserAct [High] License Tier 1 x1; Notte [High] License Tier 1 x1; ZeroWork [Med (High once hosted)] License Tier 3 x1

### Auto-scores (0-5)
- API/webhook/MCP in tier: **5** - Entry tier lists: MCP integration: Yes
- Real limits: **5** - 0/8 entry-tier items are No/0. Key: Credits per month: 10,000
- Vendor health: **3** - 69 reviews, 4.91 avg; founded 2025-06
- Price/budget fit: **3** - Entry $39 vs ~$100 November discretionary (no business tool budget); refund 60 days

> AppSumo review summary: DomScan brings together domain availability and registration details, DNS and subdomain checks, public-page scraping, technology and category checks, certificate and reputation signals, email authentication, and monitoring. It offers a REST API and supported MCP tools for compatible AI clients. Each operation has a published credit cost, and responses indicate when a check is inconclusive; a blocked lookup remains inconclusive. The AppSumo deal is a one-time lifetime license with a monthly credit allowance and no automatic renewal. The supplied information doesn’t verify customer ratings, review counts, specific AI-client integrations, pricing, or a money-back guarantee.

### FAQ (first 6)
- **What can I do with DomScan?** Use its REST APIs and MCP tools to collect public web content, research domains and DNS, inspect security and identity signals, and monitor domain or brand changes. Each operation shows its credit cost.
- **How are credits used?** Credits are shared across the public DomScan catalog. Each operation shows its cost, so you can check the amount before you run it.
- **Can I connect DomScan to an AI agent or my own app?** Yes. Call the documented REST APIs, connect a compatible MCP client, or use the Python and Node SDKs or DomScan CLI.
- **Can I run bulk or asynchronous requests?** Yes. Queue supported GET requests in batches of up to 100, or use product-specific bulk and job endpoints within their documented limits.
- **Does DomScan perform KYC or prove legal identity?** No. DomScan reports public contact, organization, social-handle, and website-declared signals; it does not perform KYC or establish legal identity.
- **How do I activate my AppSumo deal?** Open the DomScan license connection in AppSumo and authorize DomScan. Then sign in or create a DomScan account and select Connect license to link the deal; no redemption code is used.

### Top Q&A
- 2026-11-23 **Additional credits, Saas allowing and comparing to Decloak** Hi! First question: If I - for example - buy Tier 1 and reach my credits limit, is it possible to buy one of the additional one-time credit packs and add it to refill my credits balance? Second question: May I use it to build my own Application, eith
  - founder: Hi, thanks for the questions! 1. Yes. With any tier you can buy one-time credit packs from your DomScan billing page whenever you need more. They are added to the same balance, your monthly AppSumo credits are used first, and the credits you buy never expire. 2. Yes. You can build your own applications on the API, for internal use or as a commercia
- 2026-11-14 **Does the WHOIS data cover .com.br domains from Registro.br?** Pulling DNS, WHOIS, web and security data in one call is handy for agents that qualify companies. Brazil runs its own registry for .com.br, and company records there carry the CNPJ. Does DomScan return WHOIS for .com.br, and how fresh is it for newly
  - founder: Hi! Yes, .com.br is covered. DomScan queries Registro.br's own RDAP service directly, so you get the creation, update and expiry dates, status, nameservers, DNSSEC flag and the registrant and technical contact names it publishes (for example, a lookup on uol.com.br returns "Universo Online S.A." as the registrant). Results are fetched live and cach
- 2026-12-10 **I think the listing of T5 is wrong?** I think the listing of T5 is wrong? Because every feature is not included
  - founder: Yes it is, thanks for noticing. We're looking to fix it now!
- 2026-11-26 **Can we Manage Own Domains** Hi, Domain Investors have 100s of domains. Is there a feature, where we can monitor a list of our own domains, domain portfolio, expiration dates, registrar details, etc. ? How many own domains can we manage in each Tier ? We don't have to keep runni
  - founder: Hi! Yes. DomScan has a domain watchlist for exactly this. Add your domains once and we check them automatically every 6 hours, showing each domain's status, expiry date and days until expiry, with email alerts when one is about to expire. The automatic checks don't use credits; adding a domain costs 1 credit. How many domains you can watch: Tier 1 
- 2026-11-11 **JSON Data Extraction and Monitoring** Hello DomScan team, I am building a prototype that needs to display availability data from a publicly accessible booking page. Can DomScan: execute JavaScript on a webpage; capture JSON responses from fetch or XHR requests; monitor an internal JSON e
  - founder: Hi Alexandre, thanks for the detailed question. Here is what DomScan can and can't do for this today. The Scrape API (POST /v1/scrape) can render a page with JavaScript in an isolated browser (rendered mode), and it can send custom headers and cookies to the target. If you already know the URL of the JSON endpoint the page loads, you can request th

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 5 | |
| Real limits | 10 | 5 | |
| Vendor health | 10 | 3 | |
| Passive fit | 15 |  | |
| Bots that would use it | 5 |  | |
| Side-hustle angle | 5 |  | |
| Price/budget fit | 10 | 3 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py domscan` then `python3 qa_scan.py domscan`._
