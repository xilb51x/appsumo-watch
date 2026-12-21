# SCAMALYTICS  
https://appsumo.com/products/scamalytics/

**Why in this batch:** now ENDING SOON  
**Fetched:** 2026-12-21T06:32:07-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $79.0 (Plus price on listing: $71.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 6
- Rating: 5.00 from 5 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 5}; questions 15; buyers 175
- Vendor founded: 2012-06-20; dates {'start_date': '2026-11-06T12:00:00-06:00', 'end_date': '2027-01-03T23:59:59-06:00', 'schema_end_date': None, 'timer_reason': {'reason': 'General access ending', 'messaging': {'extra_large': 'Deal ends in', 'large': 'Deal ends in', 'medium': 'Deal ends in', 'small': 'Deal ends in', 'info_tip': "This deal is only in our store for a limited time. Don't miss out!"}, 'sale_ends_at': None}, 'timer_end_date': None}; ending soon: True
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $79.0 (Lifetime Deal): Monthly requests: 25,000
- **2 Codes** $158.0 (Lifetime Deal): Monthly requests: 50,000
- **3 Codes** $237.0 (Lifetime Deal): Monthly requests: 100,000
- **4 Codes** $316.0 (Lifetime Deal): Monthly requests: 250,000
- **5 Codes** $395.0 (Lifetime Deal): Monthly requests: 500,000
- **6 Codes** $474.0 (Lifetime Deal): Monthly requests: 1,000,000

### Pre-fill: overlap and gap
- AppSumo subcategory `vpn-privacy` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/1 entry-tier items are No/0. Key: Monthly requests: 25,000
- Vendor health: **3** - 5 reviews, 5.00 avg; founded 2012-06
- Price/budget fit: **2** - Entry $79 vs ~$100 November discretionary (no business tool budget); refund 60 days

> AppSumo review summary: Scamalytics promotes a fraud-detection API that combines its proprietary fraud score with data from 10 partners and geolocation information to support risk decisions for sign-ups, payments, and ad traffic. The available information does not substantiate claims about customer reviews, ratings, speed or accuracy, support, drawbacks, or a 60-day money-back guarantee. It mentions a lifetime deal, but provides no details on its terms or independent evidence of results.

### FAQ (first 6)
- **What is Scamalytics?** Scamalytics is a fraud detection platform that helps businesses identify and prevent fraudulent activities by analyzing IP addresses and user behavior to assign risk scores.
- **How does Scamalytics detect fraudulent IPs?** Scamalytics analyzes various risk factors associated with an IP address, such as proxy usage, VPN detection, geolocation anomalies, and blacklist status, to assign a fraud risk score.
- **What are the key features of Scamalytics?** Key features include real-time fraud detection, machine learning-based analysis, image and pattern recognition technology, partnership with law enforcement, and an extensive IP address database.
- **How can I integrate Scamalytics into my website or application?** Scamalytics provides an API that businesses can integrate into their platforms for automated fraud detection and real-time risk assessment.
- **Does Scamalytics offer an on-premises solution?** Yes, Scamalytics offers an on-premises MMDB file that allows customers to host the entire database within their own infrastructure, enabling unlimited, high-speed lookups with no data leaving the customer's environment.
- **What industries can benefit from using Scamalytics?** Industries such as e-commerce, cybersecurity, online services, social networking, and ad networks can use Scamalytics to prevent fraud, detect bot traffic, and block suspicious users.

### Top Q&A
- 2026-11-21 **action done scamalytics** Beside detect fraud check on IP and give scoring. what is the action can be done by scamalytics to provent the system ?
  - founder: Scamalytics is a fraud intelligence service. We give each IP address a fraud score based on the fraud we have seen on that address or on related IP addresses. We also add information from external data sets, such as blacklists and VPN, proxy and Tor data. We do not block traffic or stop fraud directly on your system. Your team decides what to do wi
- 2026-11-13 **How does the score handle Brazilian mobile carrier IPs behind CGNAT?** The 0 to 100 score with separate proxy, VPN, Tor and data center flags makes it easy to set different rules for signups and payments. Brazil is a big fraud market for both, but most mobile users there come through carrier CGNAT, so many real customer
  - founder: Thanks, Brazil is a good test case for exactly this. The score is based on fraud we’ve actually observed from an IP across our network, so it’s driven by behaviour rather than by how many people sit behind the address. A busy carrier CGNAT IP carrying mostly legitimate traffic won’t score high simply because it’s shared. One thing worth knowing: if
- 2026-11-18 **MMDB Update** I noticed that MMDB access is available upon request. Could you please clarify how often the MMDB is updated and if there is an option for automated updates?
  - founder: The MMDB database is refreshed daily, so you’ll always be working with up-to-date fraud and proxy data. Yes, updates can be fully automated. Once you have access, you can download the latest file on a schedule (for example with a daily cron job) and drop it into place, so your lookups always use the newest data without any manual steps. We’re happy
- 2026-11-18 **do you have a way for support? email? or something else? the instructions are way over my head** 
  - founder: If you’d like to connect it to your website, our API documentation at https://docs.scamalytics.com/ip-fraud-risk-api/v3/ has everything a developer needs, including example requests and responses. If you work with a web developer, it’s worth passing that link on to them. If not, just email us at support@scamalytics.com and let us know which platfor
- 2026-11-14 **Essential or Premium?** I bought tier 1, I ran a test and it says its essential tier not premium. Is this true and why? Can you explain what the difference is in the 2 modes?
  - founder: The AppSumo lifetime deal covers the Essential plan at every tier, so your account and your test results will show Essential. The tiers increase how many lookups you get each month rather than changing the plan level. Essential is our core IP fraud detection and covers first-level fraud screening. Every lookup returns our fraud score and risk level

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 2 | |
| Real limits | 10 | 5 | |
| Vendor health | 10 | 3 | |
| Passive fit | 15 |  | |
| Bots that would use it | 5 |  | |
| Side-hustle angle | 5 |  | |
| Price/budget fit | 10 | 2 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py scamalytics` then `python3 qa_scan.py scamalytics`._
