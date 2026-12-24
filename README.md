# AppSumo Watch (shadow prefilter)

Public job repo (public since Dec 10 2026) for the AppSumo Watch daily prefilter. **Shadow only.**

- Workflow: [`.github/workflows/appsumo-prefilter-shadow.yml`](.github/workflows/appsumo-prefilter-shadow.yml)
- Schedule: `30 11 * * *` UTC (6:30 AM EST; 7:30 AM ET during EDT)
- State: `appsumo-data` branch (source of truth), mirrored to NCB `778050_appsumo_watch_1` by `pipeline/ncb_sync.py` after each run.
- Dashboard: Netlify site `appsumo-watch-dash` reads NCB through Functions (public, no sign-in). Runbook: [docs/DASHBOARD.md](docs/DASHBOARD.md).
- Same-day duplicates: GitHub cron and the Cloudflare `actions-dispatch` hub can both start this workflow and `verify-api.yml`. Each skips when its own work already succeeded today (America/New_York), after a real push. The check fails open if the Actions API errors. Dispatch with `force=true` to run again (`date` or `commit_data=false` also bypasses). A `commit_data=false` dry run does not count as today's success. `APPSUMO_PREFILTER_SHADOW=false` and `APPSUMO_VERIFY_API=false` still disable the workflows entirely.
- v6 / prefilter scripts are unmodified copies of `xilb51x/command-center` `bots/appsumo-watch` at `c17d8e2`. v7 (primary scorer) is pinned to `20db6280c0b07abe721f4646ce2d2144bf9c25b8`.
- The runner never calls `gate_loop`, Pushover, inbox hooks, or any notifier (James t701u).
- Nothing is purchased. Network is allow-listed to `*.appsumo.com` HTTPS GET/HEAD.

## What it runs

`appsumo_prefilter.py --run` → `review_new.py` + `score_new_v6.py`, then (local only) `closest_to_buy.py` and `score_v7.py` (primary). v6 stays for a verdict diff.

Public AppSumo fetches only:

- `https://appsumo.com/api/v2/deals/esbrowse/?sort=latest&per_page=50&page=N`
- the same with `is_labs=true&type=lifetime-deal`
- `https://appsumo.com/products/<slug>/` (`__NEXT_DATA__`)

## Dashboard (Dec 15 2026)

- **Cards** show AppSumo's own one-line description (`deals.tagline`, from the listing's `card_description`), then bundled product facts, then a short v8 fallback.
- **Deal view** sections open and close; What it does, What to buy and API integration start open.
- **Ask the founder:** when a deal's API or credits are not confirmed, the deal view drafts a question with **Copy question** and **Ask on AppSumo** (the product's public Questions page). James posts it himself; nothing logs in or posts.
- **Founder answers:** `pipeline/qa_watch.py` reads the newest public Q&A on open Buy/Watch/Test deals (max 60 a day) and stores founder answers about API or credits in `deal-db/qa-watch.json` → NCB `deal_details.qa_answers_json`. On by default; set repo variable `APPSUMO_QA_WATCH=false` to turn it off.

## Go live (not this repo's current mode)

Needs three clean shadow days, a CTO diff review, and James's direct OK before any dashboard, alerts, spending, or keys change. Until then the four AppSumo Watch routines stay paused. Do not add a box cron. Disable (never delete) this workflow with repo variable `APPSUMO_PREFILTER_SHADOW=false`.

## Layout

| Path | Purpose |
|---|---|
| `scripts/` | Vendored pipeline (c17d8e2 pin). Do not edit in place. |
| `tools/run_shadow.sh` | Layout shim, egress guard, run, compare |
| `pipeline/` | `ncb_sync.py` (NCB mirror), `qa_watch.py` (founder-answer watch), tests |
| `dashboard/` | Netlify site: `public/`, `netlify/functions/`, tests |
| `tools/compare_shadow.py` | Diff shadow output vs the boxed catch-up baseline (or a later manual box run) |
| `appsumo-data` branch | `seen.json`, v6 and v7 master CSVs, scores.json, closest_to_buy.csv, daily INDEX, run manifests |

NCB mirror: while `WRITE_V7_SCORES` is false the daily sync does not read or write the legacy `scores` table. `scores_v8` keeps one current row per deal and updates that row in place when the score changes.

See [docs/SHADOW.md](docs/SHADOW.md).

**Knowledge transfer / AI handoff:** see [docs/KNOWLEDGE_TRANSFER.md](docs/KNOWLEDGE_TRANSFER.md).

**Daily run missing or green but empty?** See [docs/RUNBOOK-stalled-daily-run.md](docs/RUNBOOK-stalled-daily-run.md).
