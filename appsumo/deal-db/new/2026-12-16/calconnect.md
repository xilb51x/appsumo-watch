# CalConnect  
https://appsumo.com/products/calconnect/

**Why in this batch:** RADAR (labs); rating 4.5 -> 4.67  
**Fetched:** 2026-12-16T00:08:45-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $9.0 (Plus price on listing: $8.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 1
- Rating: 4.67 from 3 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 1, '5': 2}; questions 6; buyers 41
- Vendor founded: 2026-07-20; dates {'start_date': '2026-07-21T13:09:40.360176-05:00', 'end_date': None, 'schema_end_date': '2027-12-15T23:08:44.745987-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $9.0 (Lifetime Deal): Connected Google Calendars: 2

### Pre-fill: overlap and gap
- AppSumo subcategory `calendars` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **0** - No API, webhook or MCP mentioned for this deal
- Real limits: **5** - 0/1 entry-tier items are No/0. Key: Connected Google Calendars: 2
- Vendor health: **0** - 3 reviews, 4.67 avg; founded 2026-07
- Price/budget fit: **4** - Entry $9 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Do you read my calendar events?** Only the start time, end time, and recurrence rule of events on your source calendars. Titles, attendees, notes, and links never leave Google's servers.
- **Why not just share my Google Calendar with my other account?** Sharing leaks event details unless every calendar is set to "free/busy only," which most people forget. And shared calendars don't block time in TidyCall, Calendly, Cal.com, or Google's "find a time." A real event on your primary calendar does.
- **What if I turn CalConnect off?** Google watch channels close, no new mirrors are created, and existing mirrors stay in case you want them. Bulk-delete in Google Calendar takes a few clicks.
- **How many Google Calendars can I connect on the lifetime deal?** Two. Each additional calendar is $4/month, added any time from your dashboard. Cancel per-calendar whenever you want. The lifetime base never expires.
- **What happens if I refund my code?** Your account is deactivated and mirrored "Busy" blocks stay on your other calendars unless you bulk-delete them. Standard AppSumo 60-day refund window.
- **Where's my data stored?** We store encrypted OAuth tokens and a mapping of which event on your source calendar corresponds to which "Busy" block on your destinations. No event titles, no attendees, nothing else. Details in our Privacy Policy.

### Top Q&A
- 2026-08-20 **Stackable?** Is this stackable at all?
  - founder: Hey Sean! Sorry for the late reply. The AppSumo deal isn’t stackable. It includes 2 calendars for life, and you can add extra calendars through your CalConnect dashboard with a paid add-on if you need more.
- 2026-08-31 **Historical Events & Recurring Future Events** So it looks like the only way I can get historical events is to upgrade to Pro, but what about reoccurring events that have instances in the future? Is that also only available via Pro?
  - founder: Hey! Sorry I missed this. Recurring events are included in the AppSumo lifetime plan. New recurring events you create after connecting will sync without Pro. The distinction is events that were already on your calendar before you connected. Importing those requires Pro’s “Mirror existing events” feature, including an existing recurring series with 
- 2026-12-10 **Ignoring certain events?** Have a specific use case. I pay for a competitor. 2 work calendars that get synced with each other and are private (e.g events in calendar A show up as “busy” in calendar B, and vice versa). Also they have a rule that ignores any event with “busy” in
  - founder: Hey! We built this after reading your request, it’s live now for all plans. You can keep your two work calendars private with Busy blocks between them, while copying event details to your personal calendar. We also added a title filter so you can skip events containing “busy.” CalConnect automatically skips its own copies to prevent loops. You’ll f
- 2026-08-08 **What if we need more than 2 calendars?** I've got three calendars to sync. personal, startup, fte. is there an option for me?
  - founder: hey! appreciate the question. The current LTD plan only includes 2 calendars but you can add more directly from your CalConnect dashboard. Happy to help with any other questions. Nick
- 2026-07-25 **Based on the plans on your website and features, which plan does the plans on Appsumo reflect?** Based on the plans on your website and features, which plan does the plans on Appsumo reflect? By the way, thanks for answering my other question. I am considering purchasing, but I just need to know which plan I'm purchasing. If I was to go ahead, w
  - founder: I appreciate the questions! happy to answer. We created a custom AppSumo lifetime plan on the website which includes 2 Google calendars, real-time push notification sync, recurring & bidirectional mirroring, privacy-preserving "Busy" blocks and all future updates included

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
| Price/budget fit | 10 | 4 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py calconnect` then `python3 qa_scan.py calconnect`._
