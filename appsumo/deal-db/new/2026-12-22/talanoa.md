# Talanoa  
https://appsumo.com/products/talanoa/

**Why in this batch:** reviews 22 -> 32  
**Fetched:** 2026-12-22T06:32:14-0500

## Facts (from the deal page / esbrowse API)
- Entry tier: 1 Code at $95.0 (Plus price on listing: $85.5)
- Refund window: 60 days; redeem within: 60 days; max stack: 1
- Rating: 4.94 from 32 reviews; distribution {'1': 0, '2': 0, '3': 0, '4': 2, '5': 30}; questions 88; buyers 283
- Vendor founded: 2025-03-01; dates {'start_date': '2026-11-25T22:06:23.681941-06:00', 'end_date': None, 'schema_end_date': '2027-12-22T05:25:20.037991-06:00', 'timer_reason': None, 'timer_end_date': None}; ending soon: False
- Plan types: [['Lifetime Deal', None, None]]; time-limited plans: []

### Tiers
- **1 Code** $95.0 (Lifetime Deal): Lifetime Talanoa Pro: Yes; Email accounts: unlimited; Unified inbox: Yes; Conversation view: Yes; People-first inbox: Yes; Todo board: Yes; Calendars: unlimited; Local AI & Ask AI: Yes; MCP: Claude, Codex (beta): Yes; Unsubscribe, block, clean: Yes; Works offline: Yes; Mac, Windows, Linux: Yes; iPhone & Android apps: Yes; All future Pro updates: Yes

### Pre-fill: overlap and gap
- AppSumo subcategory `email-inbox-management` -> capability pool `email_aliases` (capability-pools.md section 7)
- Owned tools in that pool (capabilities.csv): ProxiedMail [Med] Code-based x1 -> Plus Plan; Shroud.email [Med] Code-based x1; Mutant Mail [Low] Code-based x2; Paced Email [Low] Code-based x1 -> Single

### Auto-scores (0-5)
- API/webhook/MCP in tier: **5** - Entry tier lists: MCP: Claude, Codex (beta): Yes
- Real limits: **5** - 0/14 entry-tier items are No/0. Key: Email accounts: unlimited; Calendars: unlimited
- Vendor health: **2** - 32 reviews, 4.94 avg; founded 2025-03
- Price/budget fit: **2** - Entry $95 vs ~$100 November discretionary (no business tool budget); refund 60 days

> AppSumo review summary: Talanoa is a founder-built email client designed around people and conversations, with todos and calendars alongside email stored on your own computer. Recent updates add dictation, AI features including MCP connections for Pro users, batch actions, alias support, and a one-time transfer of accounts and settings to a new computer. The founder says he still uses Talanoa daily, releases updates most weeks, and personally answers support messages. The available information doesn’t establish a review score, price, money-back guarantee, or reviewers’ opinions.

### FAQ (first 6)
- **Is this really lifetime?** Yes. One code gives you Talanoa Pro for life, with its future updates. No subscription.
- **How do I redeem it?** Go to talanoa.email/appsumo, enter your code and the address of the mailbox you will connect first in Talanoa. Then download the app and connect that mailbox: Pro is already on.
- **Do I need a new email address?** No. Talanoa works with the one you have: Gmail, Outlook, iCloud, Yahoo or any IMAP mailbox.
- **How many accounts can I connect?** As many as you want, with a unified inbox.
- **Do I pay for the AI?** No. The local AI is included and has no credits. It needs a computer with at least 8 GB of memory. You can also use an AI app you already pay for, such as Claude or ChatGPT: in that case names and addresses are removed, then the text goes to that company.
- **Where are my emails?** On your device and with your email provider. Not on our servers.

### Top Q&A
- 2026-12-19 **Support DeepSeek API?** 
  - founder: Not today. Talanoa has no field to paste an API key, for DeepSeek or any other provider. The AI runs in one of three ways: a local model that Talanoa downloads, Ollama, or the official Claude, ChatGPT and Gemini command-line tools signed in with your own account. I've noted the request for DeepSeek.
- 2026-12-16 **Can you set up a direct integration with Any.do which was on appsumo a few years ago?** Thankyou.
  - founder: Sure, I've noted on my roadmap 👍 Write me inside Talanoa app (support chat) and I'll send you a message when it's ready.
- 2026-12-18 **Where do you set the time after which a follow-up is generated❓** An interesting idea—automatically generated follow-ups👍
  - founder: Thanks! There's no setting for it today, the delay is fixed: a sent email shows up in "Follow up" when it has had no reply for 3 days, and stays there up to 15 days. What you can adjust is each email: snooze it so it comes back in a few days or on a date you pick, or ignore it if you don't expect an answer. And nothing is sent automatically: Talano
- 2026-12-17 **Gmail add ons and Microsofte add ins** Do we have access to integrate apps like hubspot and other email add ons that we are currently leveraging in gmail through Talanoa?
  - founder: what others third party integrations are you using so far? (I've noted Hubspot)
- 2026-12-03 **Where do we check if our appsumo subscription is active?** 
  - founder: I'm working on a new page Subscription to display your current status as "Lifetime". For now, just click on the "+" on the left sidebar, if you can add a new account, your pro lifetime is enabled.

## Rubric (fill in; weights from score.py)
| Criterion | Weight | Score 0-5 | Reason |
|---|---|---|---|
| Gap filled | 20 |  | |
| Overlap (5 = none) | 15 |  | |
| API/webhook/MCP in tier | 10 | 5 | |
| Real limits | 10 | 5 | |
| Vendor health | 10 | 2 | |
| Passive fit | 15 |  | |
| Bots that would use it | 5 |  | |
| Side-hustle angle | 5 |  | |
| Price/budget fit | 10 | 2 | |

Total = sum(score x weight) / 5  (annual "Limited License" entry plan: -5).  
Buy only if total >= 75, gap >= 4, passive >= 4, vendor >= 3, overlap >= 3 and entry <= $100 (Nov discretionary ~$100). Watch if total >= 60 and gap >= 3. Otherwise Skip (default).  
Passive = James touches nothing (a couple of minutes at most), fully automated and AI-run; no benefits or income-ceiling gating. Hands-on client services do not count. NO-GO: More Good Reviews, done-for-you social, SEO report service, card-price alert newsletter, lead lists. GO: STR welcome-kit template sold as a product.

**Verdict:** _Buy / Watch / Skip_  
**Reason:** 

_Next: read full Q&A with `python3 qa_fetch.py talanoa` then `python3 qa_scan.py talanoa`._
