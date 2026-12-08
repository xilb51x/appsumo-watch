# AppSumo Watch (shadow prefilter)

Private job repo for the AppSumo Watch daily prefilter. **Shadow only.**

- Workflow: [`.github/workflows/appsumo-prefilter-shadow.yml`](.github/workflows/appsumo-prefilter-shadow.yml)
- Schedule: `30 11 * * *` UTC (6:30 AM EST; 7:30 AM ET during EDT)
- State: `appsumo-data` branch (source of truth) plus NCB `778050_appsumo_watch` (live since Nov 30 2026; writes gated by `APPSUMO_NCB_WRITE`). See docs/KNOWLEDGE_TRANSFER.md.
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

## Go live (not this repo's current mode)

Needs three clean shadow days, a CTO diff review, and James's direct OK before any dashboard, alerts, spending, or keys change. Until then the four AppSumo Watch routines stay paused. Do not add a box cron. Disable (never delete) this workflow with repo variable `APPSUMO_PREFILTER_SHADOW=false`.

## Layout

| Path | Purpose |
|---|---|
| `scripts/` | Vendored pipeline (c17d8e2 pin). Do not edit in place. |
| `tools/run_shadow.sh` | Layout shim, egress guard, run, compare |
| `tools/compare_shadow.py` | Diff shadow output vs the boxed catch-up baseline (or a later manual box run) |
| `appsumo-data` branch | `seen.json`, v6 and v7 master CSVs, scores.json, closest_to_buy.csv, daily INDEX, run manifests |

See [docs/SHADOW.md](docs/SHADOW.md).

**Knowledge transfer / AI handoff:** see [docs/KNOWLEDGE_TRANSFER.md](docs/KNOWLEDGE_TRANSFER.md).
