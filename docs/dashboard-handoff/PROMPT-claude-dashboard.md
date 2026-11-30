# Prompt for Claude: build the AppSumo Watch real-time deal dashboard

> Paste everything below the line into Claude (Claude Code works best). The prompt assumes no prior context. Facts marked **[VERIFIED Nov 30 2026]** were checked against the repo or box files that day. Anything marked **[ASSUMPTION]** or **[PROPOSAL]** you must confirm or decide yourself.

---

## 1. Who you're building for and why
James owns a set of AppSumo lifetime deals. A bot called **AppSumo Watch** scores every new AppSumo deal with a deterministic model, **v7**. v7 is plain Python with no AI calls. Right now James only sees results as CSV and Markdown files. He wants a **web dashboard** where he can browse every deal, sort and filter, open one deal to see why it scored that way, and press **Investigate** to refresh that deal live.

**Hard rules (not negotiable):**
1. **Nothing runs on the Grok box or on James's PC.** All compute runs on GitHub Actions, Netlify, NoCodeBackend (NCB), Notte or BrowserAct.
2. **No AI or LLM calls anywhere in the pipeline or the dashboard.** Scoring stays deterministic (v7).
3. **Never buy anything.** Never add checkout or "buy" automation. Links to appsumo.com are fine.
4. **No secret values in git, logs, the browser bundle or PR text.** Use secret **names** only.
5. **No direct commits to `main`.** Open one PR per phase. The **CTO bot** reviews and merges.
6. **Read only public AppSumo data.** No login, cookies or keys for appsumo.com.
7. **No alerts or notifications** (Pushover, email, SMS) unless James approves them separately. Rule "t701u": no dashboard, alerts, spending or keys without his direct OK. James has now OK'd the dashboard itself (Nov 30 2026). Alerts are still off.

## 2. What exists today [VERIFIED Nov 30 2026]
- **Repo `xilb51x/appsumo-watch`** (private, default branch `main`, head `05e1e14`):
  - `.github/workflows/appsumo-prefilter-shadow.yml` runs on `schedule` cron `30 11 * * *` (UTC, so 6:30 AM ET in winter and 7:30 AM ET in summer) and on `workflow_dispatch` with inputs `date` and `commit_data`. It's disabled when repo variable `APPSUMO_PREFILTER_SHADOW=false`. Mode is **shadow**: no alerts, no NCB writes.
  - `.github/workflows/tests.yml`
  - `tools/run_shadow.sh` runs the pipeline: `review_new.py`, `score_new_v6.py`, `appsumo_prefilter.py --run`, `closest_to_buy.py`, then `tools/run_v7.py` / `score_v7.py`.
  - `tools/bin/curl`, `tools/allowlist_proxy.py`, `tools/egress_http.py`: an egress guard that allows HTTPS GET/HEAD to `*.appsumo.com` only.
  - `tools/compare_shadow.py`, `tools/report_gitleaks.py`, `tools/tests/`.
  - `scripts/appsumo/deal-db/{asdeal.py,review_new.py,judgments.py,score.py,score_v4.py,backtest-2026-10-29/closest_to_buy.py}`
  - `scripts/appsumo/v6/{score_new_v6.py,rescore_v6.py,make_summary.py,top_notes.py,build_pdf.py}`
  - `scripts/appsumo/v7/{score_v7.py,common.py,local_runtime.py,make_summary.py,diagnose.py,DIAGNOSIS-2026-11-30.md,SUMMARY.md,test_local_runtime.py}`
  - `docs/SHADOW.md`, `README.md`, `SOURCE.md`
- **Branch `appsumo-data`** (head `906e979`) is the current **state store**, a git branch rather than a database. It holds:
  - `appsumo/deal-db/seen.json`, `scores.json`, `raw/*.json` (354), `new/<date>/*.json|md` (856 files), `full-reassess/reassess_ALL.csv`, `backtest-2026-10-29/closest_to_buy.csv`
  - `appsumo/reports/v6-master-scores.csv`, `v7-master-scores.csv`
  - `appsumo/capabilities.csv` (owned stack, email aliases redacted)
  - `baseline/2026-11-30/*`, `runs/<date>/<run_id>/*` (per-step `.out/.err/.rc`), `shadow/STATUS.json`, `latest-compare.json`, `latest-manifest.json`
- `shadow/STATUS.json` at 2:10 PM ET Nov 30 showed `mode: shadow`, `primary_scorer: v7`, last run `46492185822` OK, `compare_ok: true`, and `ncb: "not used in v1"`.
- **Data sources (public, no login):**
  - Main catalog: `https://appsumo.com/api/v2/deals/esbrowse/?sort=latest&per_page=50&page=N`
  - Radar/Labs: `https://appsumo.com/api/v2/deals/esbrowse/?is_labs=true&type=lifetime-deal`
  - Product detail: `https://appsumo.com/products/<slug>/`, parsed from `<script id="__NEXT_DATA__">` JSON (see `scripts/appsumo/deal-db/asdeal.py`)
- **Knowledge repo `xilb51x/command-center`**, folder `bots/appsumo-watch/`. Head commit for that folder is `20db628` (Nov 30). The v7 scorer landed in `4f799d0` with CTO review in `bots/appsumo-watch/CTO_REVIEW-v7.md`.
- **NCB (NoCodeBackend)** REST API base is `https://api.nocodebackend.com`. Calls look like `GET /read/<table>?Instance=<instance>&page=1&limit=N`, `POST /create/<table>`, `PUT /update/<table>/<id>`, `DELETE /delete/<table>/<id>`, with header `Authorization: Bearer <secret>` (pattern from existing clients `ncb_mirror.py` and `ncb_alerts.py`). Each database is an "instance" with its own key. The env names are `NCB_INSTANCE` and `NCB_SECRET_KEY`. **Tables are created in the NCB dashboard UI, not over the API** (per `docs/SHADOW.md`). So a human or browser agent must create the tables from your schema spec. [ASSUMPTION: NCB supports the column types below. Check them against the NCB dashboard when the tables are created.]
- **Netlify:** a token exists for bot deploys. Plan details from Oct 28 notes are **[UNVERIFIED for this account]**. On a credit-based Free plan you get 300 credits a month, a hard cap, each production deploy costs 15 credits, and when credits run out **every** project pauses. **Design so data refreshes never need a redeploy.** "Private" project visibility (owner-only) and Netlify Identity are free. A site-wide password is Pro-only.

## 3. Target architecture
```
AppSumo public API/pages
   │  (HTTPS GET only, egress-guarded)
GitHub Actions in xilb51x/appsumo-watch
   ├─ daily scheduled scan  (existing shadow workflow, extended)
   └─ investigate.yml       (workflow_dispatch, one slug)       ← triggered by dashboard
   │  writes v7 rows (idempotent upsert)
NCB instance  appsumo_watch   (tables below)
   │  read server-side only
Netlify site  (static frontend + Netlify Functions proxy)
   └─ James's browser (desktop + phone)
Optional on-demand page check: Notte Function or BrowserAct run (behind a flag, budget-capped)
```
- The **browser never sees an NCB key, GitHub token, Notte key or BrowserAct key.** All of them live in Netlify Functions env or GitHub Actions secrets.
- "Real time" means the dashboard reads NCB live through a Function on every load and on a 60 s poll. The Investigate flow updates one deal within minutes. Do not redeploy Netlify to refresh data.

## 4. NCB schema [PROPOSAL, you finalize it in Phase 1]
Use one new instance, suggested name `appsumo_watch`. Every table gets NCB's auto `id`. Keep a natural key and upsert on it.

**`deals`** has one row per slug, with the latest facts.
`slug` (unique), `name`, `url`, `listing_type` (main/radar/select/original/plus_exclusive as AppSumo reports it), `category`/`theme`, `price`, `original_price`, `plus_price`, `refundable_days`, `average_rating`, `review_count`, `deal_status`, `has_ended` (bool), `is_ending_soon` (bool), `deadline_et` (text), `deadline_iso` (datetime), `first_seen_at`, `last_seen_at`, `last_fetched_at`, `source` (esbrowse_main/esbrowse_radar/product_page), `raw_sha256`.

**`scores`** has one row per (slug, run_id). Its columns are exactly the v7 output columns below, plus `run_id`, `scored_at`, `model` ('v7'), and `is_latest` (bool).

**`price_history`**: `slug`, `observed_at`, `price`, `plus_price`, `original_price`, `run_id`. Insert a row only when a value changed.

**`events`** (the change feed): `slug`, `at`, `kind` (`new_deal`, `price_change`, `verdict_change`, `score_change`, `ended`, `reappeared`, `deadline_set`, `investigate_requested`, `investigate_done`, `investigate_failed`), `old_value`, `new_value`, `run_id`, `note`.

**`owned_tools`**: built from `capabilities.csv` columns `name, tier_owned, codes, plan_limits, key_features, api_available, api_in_ltd, auth, best_use, bots, capability_pool, usefulness_rerated, appsumo_url, vendor_url, verified_date`. Plus `slug` (derived from `appsumo_url`), and `purchase_date` and `refund_by`. **There's no verified purchase-date source yet.** Leave those two null, and the CTO or James fills them later. **Never import** the `codes`, `auth`, `sign_in_methods` or `access_notes` values, or any email alias. Store the `codes` count only, or drop the column.

**`runs`**: `run_id`, `workflow`, `trigger` (schedule/dispatch/investigate), `started_at`, `finished_at`, `ok`, `new_count`, `changed_count`, `rc_json`, `artifact_url`.

## 5. v7 field definitions [VERIFIED from `scripts/appsumo/v7/score_v7.py` in the repo]
The CSV is `appsumo/reports/v7-master-scores.csv` on `appsumo-data`. On the box the proposal file is `/workspace/appsumo/reports/v7-proposal-2026-11-30.csv`, with the same columns minus `runtime_note`. Columns, in order:

`rank_v7, rank_v6, rank_move, slug, name, url, plus_price, v7_verdict, v7_score, v7_grade, verdict_basis, v6_verdict, v6_score, H90_0_90d, H12_6_12mo, H36_2_3y, ROUTE, PRODUCE, GAP, PASSIVE, PROOF, RISK, BREADTH, cbdo_potential, route, theme, theme_confidence, asset_classes, appsumo_reviews, appsumo_rating, listing_type, budget_fit, runtime_note, bots_that_gain, side_hustle_angle, owned_in_theme, deadline_et`

Meaning, from the script's docstring:
- **Lenses (0–5):**
  - `ROUTE`: whether a bot can drive the tool. API 5, API in a higher tier 4, CSV 3, browser 2, none 0.
  - `PRODUCE`: sellable or publishable output.
  - `GAP`: new capability compared with the owned stack.
  - `PASSIVE`: how passive the income or use is.
  - `PROOF`: AppSumo market proof. Starts at 2.5 and moves with rating shrunk toward a 4.56 prior and with log(reviews).
  - `RISK`: based on the refund window. 60 days or more 5, 30 days 3, non-refundable 1, $0 5, unknown 2.
  - `BREADTH`: how many bots gain. 0 bots 0, 1 bot 2, 2 bots 3, 3 bots 4, 4 or more 5.
- **Horizons (0–100):**
  - `H90_0_90d` = .45 ROUTE + .30 GAP + .25 RISK
  - `H12_6_12mo` = .40 PRODUCE + .35 PASSIVE + .25 GAP
  - `H36_2_3y` = .35 PRODUCE + .40 PROOF + .25 BREADTH
- **`v7_score`** = .30 H90 + .40 H12 + .30 H36. When a CBDO hand review exists, it's ×.85 plus .15 × reviewer (`cbdo_potential`).
- **`v7_grade`**: Buy-quality is 70 or more, Watch-quality 50–69.9, otherwise Skip. **`v7_verdict`** is the grade after caps, and **`verdict_basis`** lists them, separated by `; `. Skip caps: no bot route, ended or gone, a NO-GO theme. Watch caps: browser-only route, non-refundable paid deal, free or owned route already covered, and only the top 3 per theme keep Buy.
- **`budget_fit`**: price, sourced payback and refund-by date. It **never changes the verdict.** Show it in its own column.
- **`runtime_note`**: `needs_local_runtime` for desktop-agent or Chrome-extension deals (e.g. ZeroWork, ChromePilot). It's a label only and doesn't change the verdict (James, "t878u").
- **`theme_confidence`**: one of `hand (ASSIGN)`, `taxonomy (shrunk)` or `taxonomy, NOT confirmed by text -> neutral`.
- Multi-value fields: `asset_classes` is `|`-separated. `bots_that_gain` and `owned_in_theme` are `; `-separated.
- The "Watch 60+ priority queue" is **[PROPOSAL]**: `v7_verdict == 'Watch' AND v7_score >= 60`, sorted by score and then by soonest `deadline_iso`.
- "Argue against": v7 has no such column. Use `argue_against` from the v6 master (`appsumo/reports/v6-master-scores.csv`, which also has `why`, `missing_piece`, `refund_or_cancel`, `deadline_iso`, `theme`, `entry_price`, `first_scored`, `last_scored`), joined on `slug`.

## 6. Dashboard features
1. **Deal table**, sortable and filterable. Columns: verdict, v7 score, grade, name (links to the AppSumo URL), theme or category, listing type (main or Radar), price, Plus price, **end-date countdown** (from `deadline_iso` in ET), refund days, rating and reviews, `budget_fit`, `runtime_note` badge, **NEW since yesterday** badge (`first_seen_at` within the last 24 h, ET), **price changed** badge (an event in the last 7 days). Filters cover verdict, score range, theme, Radar or main, ending within N days, new only, price changed only, hide ended, and needs-local-runtime. Search by name or slug. Filter state lives in the URL so links can be shared.
2. **Watch 60+ priority queue** as its own tab.
3. **Deal drill-down** (`/deal/<slug>`):
   - v7 lens breakdown (7 bars) and the three horizons
   - v6 vs v7 verdict and rank move
   - `verdict_basis`, `budget_fit`, argue-against, `why`, `missing_piece`
   - `bots_that_gain`, `owned_in_theme` (linked to owned tools), `side_hustle_angle`, `asset_classes`
   - price history chart, event timeline
   - AppSumo rating, review count and top reviews (from `raw/<slug>.json` `top_reviews` and `reviews_summary`), plus FAQ and Q&A red flags (`qa_red_flags`)
   - links to the AppSumo page and the vendor
4. **Investigate button.** It calls Netlify Function `POST /api/investigate {slug}`. The Function checks the slug against `^[a-z0-9-]{1,80}$`, enforces a rate limit (suggested: 1 per slug per 10 min, 20 a day), and triggers the GitHub `workflow_dispatch` of `investigate.yml` with input `slug`. That workflow re-fetches that one product page, re-scores it with v7, upserts NCB and writes `investigate_*` events. The UI polls `GET /api/deal/<slug>` until `last_fetched_at` changes or 5 min pass, then shows a timeout state.
   - **Optional, behind a flag:** a Notte Function or BrowserAct run, only when the plain fetch fails. Respect existing credit limits. [VERIFIED Nov 30: the Notte monthly credit showed $0.00 left in the 6:57 AM ET log, so it's off by default.]
5. **Owned stack view** from `owned_tools`: name, tier, plan limits, API available, best use, bots, and a refund-window countdown where `refund_by` is set.
6. **Runs and health panel**: last scan time and status, plus counts from `runs` and `shadow/STATUS.json`.
7. **Mobile-friendly**: the table collapses to cards under 640 px, and touch targets are at least 44 px.
8. **Access control**: only James can view. Use Netlify "Private" visibility or Netlify Identity in invite-only mode. Every Function checks the Identity JWT if Identity is used. [Decision for the CTO and James.]

## 7. Repo layout (add to `xilb51x/appsumo-watch` on feature branches)
```
.github/workflows/appsumo-prefilter-shadow.yml   (existing; add NCB upsert step behind var APPSUMO_NCB_WRITE=true)
.github/workflows/investigate.yml                (new; workflow_dispatch input slug; same egress guard)
.github/workflows/dashboard-ci.yml               (new; lint, unit, build, gitleaks)
pipeline/ncb_sync.py         (stdlib only; CSV/JSON -> NCB upserts; idempotent; --dry-run)
pipeline/backfill_from_branch.py  (one-off: appsumo-data branch -> NCB)
pipeline/schema/ncb-schema.md     (table/column spec for whoever creates tables in NCB UI)
pipeline/tests/
dashboard/                   (Netlify base dir; static site, e.g. Vite + vanilla/Preact or plain HTML+JS)
dashboard/netlify/functions/{deals.mts,deal.mts,events.mts,owned.mts,runs.mts,investigate.mts}
dashboard/netlify.toml
docs/DASHBOARD.md            (runbook)
```
Keep the existing `scripts/` byte-identical unless a PR says why.

## 8. Secrets (names only, never values)
- **GitHub Actions secrets** (repo `appsumo-watch`): `NCB_INSTANCE`, `NCB_SECRET_KEY` (write key for the `appsumo_watch` instance). Optional, flagged off: `NOTTE_API_KEY`, `BROWSERACT_API_KEY`.
- **GitHub repo variables**: `APPSUMO_PREFILTER_SHADOW` (exists), `APPSUMO_NCB_WRITE` (new, default `false`), `APPSUMO_INVESTIGATE_ENABLED` (new).
- **Netlify env** (Functions scope only): `NCB_INSTANCE`, `NCB_READ_KEY` (read-only key if NCB offers one, otherwise the same key, which goes in the PR as a flagged risk), `GH_DISPATCH_TOKEN` (fine-grained PAT, limited to repo `xilb51x/appsumo-watch` with Actions read/write and nothing else), `GH_REPO=xilb51x/appsumo-watch`.
- A human (James or the CTO) sets every secret. You only reference the names. Never print env in logs.

## 9. Phases (one PR each, the CTO reviews and merges)
1. **Schema and sync (dry-run):** `ncb-schema.md`, `ncb_sync.py --dry-run` against fixtures from `appsumo-data`, and unit tests. No NCB writes.
2. **Backfill and daily write:** a human creates the tables in the NCB UI and sets the secrets. Then `backfill_from_branch.py` runs once from Actions and the shadow workflow gets the NCB upsert step behind `APPSUMO_NCB_WRITE`. The branch stays the source of truth until parity passes.
3. **Read API:** Netlify Functions `deals`, `deal`, `events`, `owned` and `runs`, with pagination, filtering and caching (`Cache-Control: max-age=30`).
4. **Frontend:** table, filters, drill-down, priority queue, owned view, mobile.
5. **Investigate:** `investigate.yml` plus the `investigate` Function, with rate limiting and an audit event.
6. **Hardening:** access control, a gitleaks clean result, a credit and usage note (Netlify deploy count, Actions minutes), and the `docs/DASHBOARD.md` runbook.

## 10. Acceptance tests (all must pass)
1. **Parity:** after backfill, NCB `scores` rows where `is_latest` is true match `v7-master-scores.csv` on `appsumo-data` (same slug set, same `v7_verdict` and `v7_score`). Counts by verdict match exactly.
2. **Idempotent:** running `ncb_sync.py` twice in a row makes 0 new rows in `deals`, `price_history` and `events`.
3. **Change feed:** a fixture with one changed `plus_price` gives exactly 1 `price_history` row and 1 `price_change` event.
4. **No secrets client-side:** a built bundle search for `NCB_`, `Bearer`, `ghp_`, `github_pat_` and key-like strings finds 0 hits. Gitleaks is clean.
5. **No egress beyond the allowlist** in the Actions jobs: allowed hosts are `*.appsumo.com`, `api.nocodebackend.com`, GitHub, and Notte/BrowserAct only when flagged. The egress log is in the artifact.
6. **No AI calls:** grep for `openai`, `anthropic`, `x.ai`, `generativelanguage`, `workers-ai` and `/ai/` finds 0 hits in `pipeline/` and `dashboard/`.
7. **Investigate:** dispatching a known slug updates `last_fetched_at` and writes `investigate_requested` and `investigate_done` within 5 min. A bad slug gets HTTP 400, and the 21st call in a day gets 429.
8. **Mobile:** at a 375 px viewport there's no horizontal scroll on the card view, and the drill-down is readable.
9. **Access:** a logged-out request to `/api/deals` gets 401 (if Identity), or the site can't be reached without a Netlify login (if Private).
10. **Box and PC untouched:** no file in the PR adds a cron, jobs.json entry, systemd unit, or local agent.
11. **Netlify credits:** data refresh triggers 0 production deploys. Deploys happen only on merges to `main`.

## 11. Things not to do
- Don't touch `xilb51x/box-data-mirror` or any box path (`/workspace/...`).
- Don't open or commit `products.csv`, purchase lists, `/workspace/.secrets/*`, or `capabilities.csv` columns `codes`, `auth`, `sign_in_methods`, `access_notes`, or email aliases.
- Don't add alerts, emails or Pushover.
- Don't add anything that buys, redeems or logs in to AppSumo.
- Don't use the retired "Headroom / Task Bridge" (retired Nov 8 2026).

## 12. Report at the end of each phase
Include the PR link, what changed, the test output summary, every secret name that needs setting (names only), the acceptance tests passed so far, open questions, and the estimated Netlify credits and Actions minutes per month.
