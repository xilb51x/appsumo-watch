# Chaser  
https://appsumo.com/products/chaser/

**Why in this batch:** rating None -> 5  
**Fetched:** 2026-12-01T07:48:14-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: Tier 1 (Chaser) at $59.0 (Plus price on listing: $53.1)
- Refund window: 60 days; redeem within: 60 days; max stack: 5
- Rating: 5.00 from 1 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 0, '5': 1}; questions 6; buyers 27
- Vendor founded: 2021-01-01; dates {'start_date': '2026-11-30T08:00:00.696256-06:00', 'end_date': None, 'schema_end_date': '2027-12-01T06:45:26.944382-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **Tier 1 (Chaser)** $59.0 (Lifetime Deal): Seats: 1
- **Tier 2 (Chaser)** $99.0 (Lifetime Deal): Seats: 3
- **Tier 3 (Chaser)** $149.0 (Lifetime Deal): Seats: 6
- **Tier 4 (Chaser)** $269.0 (Lifetime Deal): Seats: 12
- **Tier 5 (Chaser)** $529.0 (Lifetime Deal): Seats: 25

### Pre-fill: overlap and gap
- AppSumo subcategory `remote-collaboration` -> capability pool `None` (no mapped pool: judge by hand)
- No owned tool in that pool per capabilities.csv -> possible gap filler (check the free fallback in capability-pools.md)

### Auto-scores (0-5)
- API/webhook/MCP in tier: **2** - Page text mentions api/mcp/webhook/zapier but the entry-tier list does not confirm it (unverified)
- Real limits: **5** - 0/1 entry-tier items are No/0. Key: Seats: 1
- Vendor health: **2** - 1 reviews, 5.00 avg; founded 2021-01
- Price/budget fit: **3** - Entry $59 vs ~$100 November discretionary (no business tool budget); refund 60 days

### FAQ (first 6)
- **Is this really lifetime access?** Yes. You pay once and get lifetime access to Chaser with the number of seats in your tier, starting the day you redeem.
- **What's the difference between the tiers?** Only the number of seats. Tier 1 includes 1 seat, Tier 2 includes 3, Tier 3 includes 6, Tier 4 includes 12, and Tier 5 includes 25. Every tier gets every feature.
- **Who needs a seat?** Anyone who assigns or receives tasks as a full Slack member or multi-channel guest needs a seat. For example, one manager assigning tasks to three internal teammates needs four seats. Single-channel guests and external Slack Connect users don’t use a seat, and they can still receive tasks and remind
- **How do I get started, and does my team need new accounts?** Chaser works with your existing Slack account, so you and your teammates don’t need separate Chaser accounts. Add Chaser to your Slack workspace and activate your AppSumo license. Your team can receive, acknowledge, and complete tasks directly in Slack. If your workspace requires approval for new ap
- **Can Chaser replace Asana, Monday.com, or ClickUp?** Yes. Chaser is a comprehensive project management solution you can run your entire team on. Organize projects in Slack channels, assign and track tasks, build recurring workflows and checklists, and oversee progress with dashboards, reports, and calendar views. Your team manages work where they alre
- **How is Chaser different from Slack Lists?** Slack Lists is a basic task list that lives in a separate tab. Chaser is a complete project management solution built into your Slack conversations. Chaser goes well beyond basic tracking with repeating tasks, group assignments, volunteer requests, checklists, dashboards, and scheduled reports. It a

### Top Q&A
- 2026-11-30 **AI Agents In Slack** So if your running say multiple agents in Slack would each require a seat?
  - founder: Nope! Your agents can use Chaser at no cost. Agents can assign tasks to humans, and humans can even assign tasks to agents. Agents do not require seats and there is no cost to use this feature.
- 2026-11-28 **Requests for Chaser Developers - 2 of 3** (2/3) 3. Time zone control for due_time Request: Document which time zone due_time uses. Accept timezone_id on create/update, not only return it. Why: due_time is "HH:MM" with no zone input. Our P1s have 15-minute deadlines, and some VAs are in the P
  - founder: 3. Time zone control for due_time Providing a custom zone is supported when due date detection from task text is turned on. It makes sense to have explicit support for optional timezone parameter in the API - thank you for this request! We will add it by Tuesday next week. 4. Minute/hour reminders Confirming you can disable reminders via API by set
- 2026-11-28 **Requests for Chaser Developers - 1 of 3** Hi Chaser team (1/3). We want to use Chaser's API to mirror shift alerts for a small ops team; our system manages tasks and VAs act in Slack. Are any of these on your roadmap? Please say planned (with timing), considering or not planned, and any work
  - founder: Hi! 1. Close lock Restricting assignee from completing a task is not currently planned. That said we could work with you on addressing the root cause: what are the situation when assignee clicks by mistake, under what conditions they are supposed to able to complete tasks - etc. 2. Idempotency key We could add this within 1-2 weeks if you decide to
- 2026-11-28 **Requests for Chaser Developers - 3 of 3** (3/3) 6. Richer, ordered webhooks Request: Add a sequence number or updated_at (events arrive out of order), task_completed/task_reassigned events, an actor field, replay, and a warning before auto-disable after 100 failures. Today: A 15-minute sweep
  - founder: 6. Richer, ordered webhooks Each task includes time of update, completion as well as audit log in the history field. The payload will include all tasks information that is available via tasks.info. If I did not get your question right, please let me know. Feel free to reach out to support@trychaser.com if that's more convenient. > and a warning bef
- 2026-11-28 **Seats** Hello, What does it mean by 1 seat? Because if I were the only one using Chaser, that wouldn't work. Right? Does it mean I can add one people to my account (other than me)? I know this focuses more on Slack, but do you plan on adding Whatsapp reminde
  - founder: Hi! You are right, 1 seat is only meaningful to try it out yourself. To use it with your team, you can buy additionals seats within the app at a regular price later, or, upgrade your tier in AppSumo, as long as the campaign is running. Unfortunately, we do not currently have plans to support Whatsapp

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 2 | |
| Real limits | 10 | 5 | |
| Vendor health | 10 | 2 | |
| Passive fit | 15 |  | |
| Bots that would use it | 5 |  | |
| Side-hustle angle | 5 |  | |
| Price/budget fit | 10 | 3 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py chaser` then `python3 qa_scan.py chaser`._
