# Fieldmox  
https://appsumo.com/products/fieldmox/

**Why in this batch:** RADAR (labs); rating None -> 3.5  
**Fetched:** 2026-12-10T12:11:04-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Solo at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 4
- Rating: 3.50 from 2 reviews; distribution {'1': 0, '2': 1, '3': 0, '4': 0, '5': 1}; questions 7; buyers 8
- Vendor founded: 2023-12-10; dates {'start_date': '2026-11-26T10:56:25.129264-06:00', 'end_date': None, 'schema_end_date': '2027-12-10T11:11:04.180648-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Solo** $49.0 (Lifetime Deal): Users: 2; Businesses: 1; AI credits per month: 100; Storage: 10 GB; API, MCP and webhooks: No; Custom portal domain and white label: No
- **Crew** $149.0 (Lifetime Deal): Users: 6; Businesses: 1; AI credits per month: 300; Storage: 50 GB; API, MCP and webhooks: Yes; Custom portal domain and white label: No
- **Company** $349.0 (Lifetime Deal): Users: 15; Businesses: 2; AI credits per month: 800; Storage: 150 GB; API, MCP and webhooks: Yes; Custom portal domain and white label: Yes
- **Multi** $599.0 (Lifetime Deal): Users: 40; Businesses: 5; AI credits per month: 2,000; Storage: 500 GB; API, MCP and webhooks: Yes; Custom portal domain and white label: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `scheduling-bookings` -> capability pool `scheduling` (capability-pools.md section 21)
- Owned tools in that pool (capabilities.csv): Sidekick Ai [Low] Code-based x1 -> 1 Code

### Auto-scores (0-5)
- API/webhook/MCP in tier: **1** - Entry tier says: API, MCP and webhooks: No
- Real limits: **4** - 2/6 entry-tier items are No/0. Key: Users: 2; Businesses: 1; AI credits per month: 100; Storage: 10 GB
- Vendor health: **0** - 2 reviews, 3.50 avg; founded 2023-12
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Is this really lifetime access?** Yes. Lifetime means your current plan plus all updates to the features in it, for as long as Fieldmox runs; new modules added later may be paid add-ons.
- **How do AI credits work?** Each plan gets a set number of AI credits every month, and each AI task uses credits based on its size. Credits beyond the monthly allowance are a paid top-up, because every AI task has a real cost to run.
- **Does each technician need a user?** Yes. Everyone who logs in, office staff or technician, uses one user on your plan.
- **Can you move my data from Jobber, Housecall Pro or a spreadsheet?** Yes. Send us your exports (clients, properties, services and open jobs) and we import them for you at no extra cost.
- **Does Fieldmox work with QuickBooks?** Yes. QuickBooks Online sync is in every plan and sends clients, invoices and payments to QuickBooks.
- **Is there a mobile app for technicians?** Yes. Technicians use the Fieldmox app on iPhone and Android to see their visits, fill checklists, take photos and collect signatures.

### Top Q&A
- 2026-12-09 **Electrician** Hi, I have an electrician Business in London, so I wanted to know will it work, for UK, and what payment service providers will I be able to use for the invoices. Also if I went for tier 4, and Storage is not enaugh on the near future, can i delete o
  - founder: Hi, Thanks for the questions, and good to hear from an electrician in London. 1. Does it work in the UK? Yes. You can set your business currency to GBP, use your UK time zone, add your VAT number and VAT rates (they show on quotes and invoices), and use UK addresses. The mobile apps work for your team on site. If you use QuickBooks Online, Fieldmox
- 2026-12-05 **Additional interface languages for field apps** Are there plans to make the platform available in additional languages beyond English in the near future? While the person setting up the platform for a company may speak English, many field engineers and technicians do not, which makes it difficult 
  - founder: we do have additional languages, spanish, german, french and greek, more coming soon, which language are you looking for ?, can add it
- 2026-12-07 **Questions on Upfront Payments/Deposits, Coupon Codes, and ACH Support** Hi,your product looks great but before jumping in, I have a few quick questions about how invoicing and payments are handled: 1. Pre-Service Payments & Deposits: Is there a way to require customers to pay an invoice or place a deposit before a job is
  - founder: Hi, thanks! 1. Deposits: Yes. On a fixed-price job you can set a deposit (like 30%) and Field Mox sends a deposit invoice first, then the balance invoice. Your customer pays the deposit online. It won't block scheduling until the deposit is paid yet, but you can see whether it's paid before you book. 2. Coupons: Not yet. Right now you add a discoun
- 2026-11-30 **Can customers book a Fieldmox appointment in São Paulo time?** I like that bookings from the public form land in the dispatch schedule. If a service team in São Paulo shares that form with local customers, can both the customer and the dispatcher see the appointment in São Paulo time?
  - founder: yes, this can be done
- 2026-12-05 **Plans for asset management and parts inventory?** Are there plans to add asset management, asset tracking with an action log, and a parts inventory to Fieldmox in the near future? In our workflow, engineers and technicians often work on assets assigned to a specific company. During service, they nee
  - founder: Yes, all three are coming, and most of the work is already done: - **Asset management.** Assets are stored against the client company and its sites, with details such as serial number, model and install date. - **Asset history and action log.** Technicians link assets to a job or visit and log what they did on each one. Every asset keeps a full ser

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

_Next: read full Q&A with `python3 qa_fetch.py fieldmox` then `python3 qa_scan.py fieldmox`._
