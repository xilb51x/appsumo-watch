# AppSumo catch-up scan - Mon Nov 30 2026 (America/New_York)

Catch-up only. Last prior scan: Fri Oct 30 2026. All four routines left **paused** (not unpaused, edited, or created). No box jobs touched. No purchases, no payment pages, no messages sent.

Live `appsumo_prefilter.py --run --date 2026-11-30` **worked on the first try**. Public esbrowse + deal-page HTTP were all 200. Unreadable deal pages: 0. No fetch-retry fix was needed. Runtime about 5.5 minutes (12:50–12:56 PM ET).

Before the run, three pipeline scripts were missing from the live paths and were restored from `/workspace/appsumo-watch-offload-20261112/scripts/` (byte-identical to the existing `.bak_dualwrite_20261121_stageb` copies for `score_new_v6.py` and `closest_to_buy.py`):
- `/workspace/appsumo/v6/score_new_v6.py`
- `/workspace/appsumo/v6/rescore_v6.py` (required by the scorer; not executed as a writer)
- `/workspace/appsumo/deal-db/backtest-2026-10-29/closest_to_buy.py`

Backups taken first: `seen.json.bak-20261130`, `scores.json.bak-20261130`, `v6-master-scores.csv.bak-20261130`. `scores.json` (v1 store) was not rewritten; v6 writes the master CSV only.

## Listing vs Oct 30

- Live now: **942** deals (506 main + 542 Radar/labs). Oct 30 was 513 live (349 main + 164 Radar).
- Radar growth is real: Radar rows have `is_labs=true` and `listing_type=labs`, not a broken filter.
- Flagged 598 (503 NEW + 95 changed). Template-only (rating/reviews/end-soon on Skip deals): 72.
- Gone from listing since Oct 30: **76**.
- Unreadable: **0**.

## New deals since Oct 30

| Source | New deals | Watch | Buy | Skip |
|---|---:|---:|---:|---:|
| Main listings | 87 | 5 | 0 | 82 |
| AppSumo Radar (labs) | 416 | 14 | 0 | 402 |
| **Total new** | **503** | **19** | **0** | **484** |

No new deal is a v6 **Buy**. None of the 19 Watch rows pass the sourced 12-month payback gate (`FAIL: no sourced base-case saving`). Auto-score only; no CBDO review. James's Plus 10% off is already in the Plus prices below (from the listing `plus_discount_price` / seen.json, each with its deal-page URL).

**Mapping caveat:** every new Watch was auto-themed `automation_glue` because AppSumo tagged the subcategory `no-code-automation`, `workflow-automation`, or `apis-integrations`. That is why a Mac eye-break app (Twenty Eyecare) landed as Watch. Treat the 54.1 Radar Watch list as a CBDO shortlist, not a buy list. ZeroWork and Kahlpa Sync also lean into lead-scraping / Instagram DM outreach, which sits next to existing NO-GO lead-list rules; the auto-scorer did not Skip them.

Bots named on the automation_glue theme for all 19: Technology, Marketing, Project Manager, Deal Watcher.

### New Watch — main listings (5)

- **Boost.space AgentOS** — $80.10 Plus (entry $89), v6 60.0 / B / Watch — https://appsumo.com/products/boostspaceagents/ — Permissioned AI agents over 1,400+ apps, with API/MCP. Side hustle: only if it can run a real owned workflow with no James minutes; unproven. **Deadline: Tue Dec 1 2026 1:00 PM ET** (page timer: Black Friday sale ends).
- **ZeroWork** — $98.10 Plus (entry $109), v6 60.0 / B / Watch — https://appsumo.com/products/zerowork/ — AI TaskBots that drive websites (scrape, comment, DM). Side hustle: possible outreach automation, but this is close to ruled-out lead-list work; needs a CBDO NO-GO check. **Deadline: Tue Dec 1 2026 1:00 PM ET** (Black Friday).
- **Prompt Architects** — $35.10 Plus (entry $39), v6 54.1 / B / Watch — https://appsumo.com/products/prompt-architects/ — Turns a vague prompt into a structured instruction. Side hustle: none direct; at best a small Quality-of-prompt helper. Price increase timer: Mon Dec 7 2026 1:00 PM ET.
- **brainer.ceo** — $53.10 Plus (entry $59), v6 54.1 / B / Watch — https://appsumo.com/products/brainer/ — “AI team that builds, markets, and sells.” Side hustle: vendor pitch is a hands-off company runner; treat as unproven until a dated use exists. No end date on the page.
- **Triplo AI** — $71.10 Plus (entry $79), v6 54.1 / B / Watch — https://appsumo.com/products/triplo-ai/ — Brings any model plus an agent into the current app. Side hustle: none; it's a personal productivity overlay. **Deadline: Tue Dec 1 2026 1:00 PM ET** (Black Friday).

### New Watch — Radar (14)

- **ChromePilot** — $17.10 Plus (entry $19), v6 60.0 / B / Watch — https://appsumo.com/products/chromepilot/ — In-browser Chromium AI agent (read/act on any page), Zapier/Make/n8n flags. Side hustle: only as a cheap browser-agent test for bot chores; no sourced saving yet. No end date.
- **Twenty Eyecare** — $8.10 Plus (entry $9), v6 54.1 / B / Watch — https://appsumo.com/products/twenty-eyecare/ — Mac menu-bar 20-20-20 eye-break nudges. Side hustle: none. Watch is almost certainly a taxonomy artifact (`workflow-automation`).
- **GravityMonet AI & Automation Suite** — $35.10 Plus (entry $39), v6 54.1 / B / Watch — https://appsumo.com/products/gravitymonet-ai-automation-suite/ — Offline n8n JSON workflows, GEO/JSON-LD, WP add-on, a backtester and an FFmpeg tool. Side hustle: GEO/n8n pack for sites, only if a WordPress/n8n use is real.
- **MockAPI Dog** — $35.10 Plus (entry $39), v6 54.1 / B / Watch — https://appsumo.com/products/mockapi-dog/ — Instant mock REST/LLM endpoints. Side hustle: none for James; a dev-test utility.
- **AnyOAuth** — $44.10 Plus (entry $49), v6 54.1 / B / Watch — https://appsumo.com/products/anyoauth/ — One OAuth account for apps a coding agent builds. Side hustle: none unless we ship apps that need sign-in.
- **Darvix AI** — $44.10 Plus (entry $49), v6 54.1 / B / Watch — https://appsumo.com/products/darvix-ai/ — “Six AI employees” for site, chat, bookings, inbox. Side hustle: possible small-business inbox/booking agent; hands-on risk is high.
- **Kahlpa Sync** — $44.10 Plus (entry $49), v6 54.1 / B / Watch — https://appsumo.com/products/kahlpa-sync/ — Auto-DMs everyone who comments a keyword on Instagram. Side hustle: comment-to-DM capture, but this is outreach automation; CBDO should check against NO-GO lead rules.
- **LetsVoice** — $44.10 Plus (entry $49), v6 54.1 / B / Watch — https://appsumo.com/products/letsvoice/ — Voice notes to scheduled tasks and tool updates. Side hustle: none; it's a personal capture tool.
- **NativeShip** — $44.10 Plus (entry $49), v6 54.1 / B / Watch — https://appsumo.com/products/nativeship/ — Turn an API into branded n8n/Make/Zapier nodes. Side hustle: only if we sell or maintain an integration; not a passive income tool on its own.
- **Owl Agent** — $44.10 Plus (entry $49), v6 54.1 / B / Watch — https://appsumo.com/products/owl-agent/ — Inbox/calendar/CRM via WhatsApp, iMessage or Telegram. Side hustle: none; assistant for James's own admin (new slug; an older `owl-agent-1ed1c254` listing is gone).
- **Toone** — $44.10 Plus (entry $49), v6 54.1 / B / Watch — https://appsumo.com/products/toone/ — Natural-language workflows that use AI only for judgment (“Grokbot meets n8n”). Side hustle: possible token-saving glue if it actually replaces Grok turns; no sourced turn counts yet.
- **Vibe Coder Planner** — $44.10 Plus (entry $49), v6 54.1 / B / Watch — https://appsumo.com/products/vibe-coder-planner/ — Breaks an app idea into tasks and routes each to a cheaper model. Side hustle: none; a coding-planner.
- **Dokyumi BYOK** — $53.10 Plus (entry $59), v6 54.1 / B / Watch — https://appsumo.com/products/dokyumi-byok/ — PDF/image to structured data with a saved schema; inference billed on OpenRouter. Side hustle: invoice/PDF extraction if a dated document flow exists; workspace is LTD, usage is not.
- **Rerun — AI Coworkers** — $107.10 Plus (entry $119), v6 54.1 / B / Watch — https://appsumo.com/products/rerun/ — “AI coworkers” with a computer and 200+ apps. Side hustle: vendor pitch is hands-off work; unproven, and over the $100 CEO-sign-off line. No end date on the page.

## Ended Watch deals (no longer live Watch in the master)

Confirmed on the live deal pages this run (HTTP 200, `has_ended=true`, `deal_status=Ended`, `browse=expired`). Pages saved under `ended-watch-pages/`. The master now marks them **Skip** so they are not counted as live Watch and are out of `closest_to_buy`.

| Deal | Prior Plus | Stored / page end | URL |
|---|---:|---|---|
| Mini Course Generator | $89.10 | Thu Nov 5 2026 12:59 AM ET | https://appsumo.com/products/mini-course-generator/ |
| Seline | $53.10 | Mon Nov 2 2026 12:59 AM ET | https://appsumo.com/products/seline/ |
| Litlyx | $35.10 | no end_date on page; ended flag on page | https://appsumo.com/products/litlyx/ |
| PostSpread | $62.10 | no end_date on page; ended flag on page | https://appsumo.com/products/postspread-79bdc126/ |

**AdaptlyPost did not end.** The Oct 30 1:00 PM ET deadline was extended. It is still a live Watch at **$53.10 Plus** (T1 still $59 / $53.10). T2 rose $129→$139 and T3 $299→$329. New end date: **Fri Dec 18 2026 12:59 AM ET**. https://appsumo.com/products/adaptlypost/ — the old missing-piece line (“API test before Oct 30 1 PM (not possible)”) is stale and should be rewritten if CBDO/CMO re-open it.

## Notable price changes (existing deals)

Watch / owned:

- **U2L AI (OWNED, bought Oct 29 at $19 Pro):** listing is now **$49 Pro / $99 Growth / $159 Advanced**, Plus **$44.10** on Pro (was $29 / $26.10 Plus on Oct 30). https://appsumo.com/products/u2l-ai/ — the locked-in buy is still the cheaper code. 60-day refund still runs to about Dec 28 2026; flag unused use on Dec 20. Master Plus price updated; lenses and Watch verdict kept (v6 57.0).
- **AdaptlyPost:** T1 Plus unchanged at $53.10; higher tiers up; end date extended as above.
- Other prior Watch deals (PosteAhora $22.50, BulkPublish $53.10, Pin Generator $89.10, SocialClaw $35.10, Sociahive $71.10, Pixeldrive $44.10, Inrō $53.10, Aivolut Books $53.10, ApiX-Drive $62.10, KingSumo $0, Zaprep $35.10): **no listing price change**.

Other listing moves (all still Skip after re-price):

- Price up: Admaxxer $39→$49 ($35.10→$44.10 Plus), BookZero $39→$49 ($35.10→$44.10), NudgeForMe $39→$49 ($35.10→$44.10), runner-ai $69→$79 ($62.10→$71.10), UPDF $69→$95 ($62.10→$85.50), Csuite $49→$63 ($44.10→$56.70), marketplace-internal-linking $49→$59 ($44.10→$53.10), MeetMouse $5→$12 ($4.50→$10.80).
- Price down: Agentflow $49→$19 ($44.10→$17.10 Plus), PleaseRamble $79→$39 ($71.10→$35.10).
- Domain Monitor Plus $44.96→$44.95 (rounding only).

23 previously scored deals were re-priced in the master (lenses kept where $0 vs paid did not flip).

## Closest-to-buy top 10 (after ended flags)

From `/workspace/appsumo/deal-db/backtest-2026-10-29/closest_to_buy.py` against the updated master. Closeness = v6 score, plus 10 for a sourced/combo or $0 deal. Mini Course Generator, Seline, Litlyx and PostSpread are out. No Buy. None of the priced rows pass payback.

| # | Closeness | Deal | Plus | v6 | Missing piece |
|---|---:|---|---:|---:|---|
| 1 | 76.9 | PosteAhora (owned) | $22.50 | 66.9 | CMO proof that the CSV upload (not content) is the bottleneck |
| 2 | 73.0 | Pin Generator | $89.10 | 63.0 | Free box-script pin run measured first (opt-ins per 100 visitors) |
| 3 | 67.0 | U2L AI (owned) | $44.10 listing (bought at $19) | 57.0 | GA4 UTM attribution failing after 100 visits |
| 4 | 64.4 | BulkPublish | $53.10 | 64.4 | PosteAhora and SocialClaw both failing the API test |
| 5 | 63.1 | KingSumo (Plus exclusive, $0) | $0.00 | 53.1 | A dated giveaway from Marketing (claim within 60 days of activation) |
| 6 | 62.5 | SocialClaw | $35.10 | 62.5 | PosteAhora API test result (fallback only) |
| 7 | 62.5 | AdaptlyPost | $53.10 | 62.5 | Stale “test before Oct 30” line; deal now ends Dec 18 |
| 8 | 61.0 | Sociahive | $71.10 | 61.0 | PosteAhora failing AND 10+ IG comments a week |
| 9 | 60.0 | ChromePilot (new, Radar) | $17.10 | 60.0 | Auto-scored only; needs a sourced saving |
| 10 | 60.0 | Pixeldrive | $44.10 | 60.0 | Box pin script failing in GitHub Actions |

Boost.space AgentOS and ZeroWork also sit at v6 60.0 but are more expensive than ChromePilot/Pixeldrive, so they did not make this top 10. Their Black Friday timers end **Tue Dec 1 2026 1:00 PM ET**.

## Master after this run

1029 scored rows: **0 Buy / 32 Watch / 997 Skip** (was 0 / 17 / 509 of 526). 32 Watch = 13 still-live prior Watch + 19 new auto Watch.

Refund checkpoint unchanged: PosteAhora and U2L AI, flag Dec 20 2026, window to about Dec 28 2026. No other refund deadline is due.

## Files changed

- Restored: `/workspace/appsumo/v6/score_new_v6.py`, `/workspace/appsumo/v6/rescore_v6.py`, `/workspace/appsumo/deal-db/backtest-2026-10-29/closest_to_buy.py`
- Backups: `/workspace/appsumo/deal-db/seen.json.bak-20261130`, `/workspace/appsumo/deal-db/scores.json.bak-20261130`, `/workspace/appsumo/reports/v6-master-scores.csv.bak-20261130` (plus `.bak-20261130-pre-ended-flag` and `.prev` / `.prev-ended-flag` from later writes)
- Updated: `/workspace/appsumo/deal-db/seen.json` (updated 2026-11-30, 942 live), `/workspace/appsumo/reports/v6-master-scores.csv`
- New scan pack: `/workspace/appsumo/deal-db/new/2026-11-30/` (INDEX.md, 598 deal json/md briefs, `ended-watch-pages/` for the four ended Watch pages, this SUMMARY.md)
- Updated: `/workspace/appsumo/deal-db/backtest-2026-10-29/closest_to_buy.csv`
- Not changed: `scores.json` (backed up only), routines, box jobs
