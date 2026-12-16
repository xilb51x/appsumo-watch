# Bookingistic  
https://appsumo.com/products/bookingistic/

**Why in this batch:** RADAR (labs); NEW deal  
**Fetched:** 2026-12-16T15:23:50-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Bookingistic lifetime at $49.0 (Plus price on listing: $44.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 1
- Rating: None from 0 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 0}; questions 0; buyers 0
- Vendor founded: 2026-07-30; dates {'start_date': '2026-12-16T13:07:57.855862-06:00', 'end_date': None, 'schema_end_date': '2027-12-16T14:23:50.197678-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Bookingistic lifetime** $49.0 (Lifetime Deal): Hosted workspaces: 1; Active staff members: 3; New appointments / month: 50; Active services: 5; Public booking page: Yes; Front desk and walk-ins: Yes; Recurring group classes: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `scheduling-bookings` -> capability pool `scheduling` (capability-pools.md section 21)
- Owned tools in that pool (capabilities.csv): Sidekick Ai [Low] Code-based x1 -> 1 Code

### Auto-scores (0-5)
- API/webhook/MCP in tier: **0** - No API, webhook or MCP mentioned for this deal
- Real limits: **5** - 0/7 entry-tier items are No/0. Key: Hosted workspaces: 1; Active staff members: 3; New appointments / month: 50; Active services: 5
- Vendor health: **0** - 0 reviews; founded 2026-07
- Price/budget fit: **3** - Entry $49 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Do I need WordPress to use Bookingistic?** Bookingistic runs as a hosted workspace with a public booking page. Share the link from your website, social profile, or email. The free Bookingistic plugin is also available separately on WordPress.org for bookings you manage inside WordPress.
- **How does the Bookingistic WordPress connection work?** The optional Bookingistic Cloud Bridge is in preview. It displays your published services on WordPress and sends visitors to the hosted booking page. You can share that page from a WordPress button today. Appointments from the standalone plugin stay on your WordPress site.
- **Can I use bookings with my calendar?** Guests can download an appointment as an .ics calendar event. In the hosted workspace, an administrator can import a supported .ics file to block busy times and upload a new snapshot when the schedule changes. The separate free WordPress plugin offers optional Google Calendar sync with your own OAut
- **Can I bring over my existing contacts?** Use Migration Center to preview a supported contacts CSV before importing it. Review the import summary and roll back that import if needed.
- **Can Bookingistic handle questions before someone books?** Publish answers about your services and booking policies. Guests can send a question for your team to review when they need more help.
- **Can staff add appointments for walk-in guests?** Yes. Staff can pick an opening, enter the appointment, and check the guest in from the front desk.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 0 | |
| Real limits | 10 | 5 | |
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

_Next: read full Q&A with `python3 qa_fetch.py bookingistic` then `python3 qa_scan.py bookingistic`._
