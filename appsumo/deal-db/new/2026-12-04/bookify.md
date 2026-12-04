# Bookify  
https://appsumo.com/products/bookify/

**Why in this batch:** RADAR (labs); rating None -> 5  
**Fetched:** 2026-12-04T06:31:24-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Starter at $29.0 (Plus price on listing: $26.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 3
- Rating: 5.00 from 1 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 1}; questions 8; buyers 8
- Vendor founded: 2025-12-15; dates {'start_date': '2026-11-12T10:55:01.263183-06:00', 'end_date': None, 'schema_end_date': '2027-12-04T05:27:07.266746-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Starter** $29.0 (Lifetime Deal): Locations: 1; Staff members: 3; Appointments/month: 300; Google Calendar sync: No; Apple/CalDAV sync: No; Online payment fee: 1.4%
- **Pro** $59.0 (Lifetime Deal): Locations: 3; Staff members: 10; Appointments/month: Unlimited; Google Calendar sync: Yes; Apple/CalDAV sync: Yes; Online payment fee: 0%
- **Business** $89.0 (Lifetime Deal): Locations: Unlimited; Staff members: Unlimited; Appointments/month: Unlimited; Google Calendar sync: Yes; Apple/CalDAV sync: Yes; Online payment fee: 0%

### Pre-fill: overlap and gap
- AppSumo subcategory `scheduling-bookings` -> capability pool `scheduling` (capability-pools.md section 21)
- Owned tools in that pool (capabilities.csv): Sidekick Ai [Low] Code-based x1 -> 1 Code

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions mcp but the entry-tier list does not confirm it (unverified)
- Real limits: **4** - 2/6 entry-tier items are No/0. Key: Locations: 1; Staff members: 3; Appointments/month: 300; Google Calendar sync: No
- Vendor health: **0** - 1 reviews, 5.00 avg; founded 2025-12
- Price/budget fit: **4** - Entry $29 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **What exactly is Bookify?** Bookify is online booking and scheduling software for service businesses, giving customers a branded page to book themselves while the business gets a team calendar, SMS reminders and online payments.
- **Do my customers need to install anything?** No, customers book through a web link, no app install required.
- **Does it work with the calendar I already use?** Yes, Bookify syncs two-way with Google Calendar and Apple/iCloud via CalDAV, so bookings and busy events stay in sync in both directions.
- **How do the SMS reminders work?** Bookify sends an automatic SMS confirmation when a booking is made, plus reminders 24 hours and 2 hours before the appointment. Each timing can be switched off.
- **Can I ask customers to pay when they book?** Yes, Bookify supports pay-to-book card payments via Stripe during booking, and unpaid holds release the slot automatically.
- **Can my whole team use it?** Yes, you can invite staff by email, assign owner/admin/manager/staff roles, and each person gets their own calendar column.

### Top Q&A
- 2026-12-03 **French language** Do u support french language?what your whitelabel stand for? Do u offer custom domains for agencies? Please let me know so i can buy
  - founder: Hi, thanks for your interest! French: yes. Your booking page, confirmation and reminder emails, and SMS/WhatsApp messages are already available in French, among 20 languages. You can set French as your business's language, or let the page follow each visitor's browser language. Full multi-language support, including French throughout the dashboard 
- 2026-12-02 **Sync Charm EHR** Can I sync with Cham EHR which is used in medical field doctors office HIPPA and can it take all payments for appointments online booking? Thanks
  - founder: Hi, thanks for asking! ChARM EHR: Bookify doesn't connect to ChARM today. It syncs with Google Calendar and CalDAV calendars. HIPAA: Bookify isn't HIPAA-compliant and we can't sign a Business Associate Agreement (BAA). If your booking details include patient health information, Bookify wouldn't be the right fit for that use, and I'd rather tell you
- 2026-12-02 **More styling** Hi, is there any more styles available? Whats the sequencing too?
  - founder: Hi, Andrea! Thanks for reaching out. Styles: right now there's one booking page design, which you can make your own with your brand colour, logo, header image and "about" text. The colour is used on buttons and selected dates, and the text on it adjusts automatically so it stays readable. You can change all of this in Business settings. We are plan
- 2026-11-28 **MCP?** 
  - founder: Hello! No MCP support currently. Do you need MCP Server support?
- 2026-11-23 **Hello, can each location be like its own independent business?** you mention, you can assign staff to each location, but i am confused of what a location truly represents? its like only agencies managing multiple businesses would be interested in an unlimited location.
  - founder: Hi! Thank you for the message! When you create an account you can have one organization attached to your account with one booking page. Each organization can have multiple locations (with staff members and services for each location). You can have a manager for each location and staff members. Each location have their own booking page like bookify.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 2 | |
| Real limits | 10 | 4 | |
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

_Next: read full Q&A with `python3 qa_fetch.py bookify` then `python3 qa_scan.py bookify`._
