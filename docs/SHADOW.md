# Shadow prefilter

## Why a dedicated repo

`xilb51x/command-center` holds the Nov 12 knowledge offload, including `bots/appsumo-watch`. It is the script source pin (`c17d8e2`), not a job runner. A private `appsumo-watch` repo keeps the scheduled workflow and the `appsumo-data` branch out of that knowledge tree.

## Rules in force

- James t767u: nothing runs on the box; GitHub Actions (this workflow) is the host. Notte/NCB remain available for other jobs; this v1 uses a data branch because NCB table creation needs the dashboard UI.
- James t701u: no dashboard, alerts/Pushover, spending, or keys without a direct OK. The shadow does not call `gate_loop` or any notifier.
- Migration: shadow first, auto-rollback on failure (data worktree reset to the previous `appsumo-data` SHA; no push on failure), disable never delete, log in `STATUS.md`, gitleaks-clean pushes, no secrets in output or git.

## Script source

All pipeline scripts were copied from `xilb51x/command-center` @ `c17d8e2f9e18aae5e8c3e87574f836e76a7ebddf` and are byte-identical to the live box copies restored from the Nov 12 offload on Nov 30 (md5s in `SOURCE.md`). The live `/workspace/appsumo` tree is read-only for this work.

Unmodified scripts hardcode `/workspace/appsumo` and `/workspace/knowledge/technology/snippets/appsumo_prefilter.py`. The runner creates that layout on the Actions VM (does not touch the real box).

## Seed (Nov 30, 2026, America/New_York)

Taken from the live catch-up (12:50–12:56 PM ET, HTTP 200) after a secret/email-alias scan:

- `seen.json` (written 12:56 PM ET)
- `reports/v6-master-scores.csv` (12:58 PM ET) — 1,029 rows, 0 Buy / 32 Watch / 997 Skip
- `deal-db/backtest-2026-10-29/closest_to_buy.csv` (12:58 PM ET)
- `scores.json` was **not** rewritten by the catch-up; the file is included because the prefilter reads verdicts from it
- `capabilities.csv` from command-center (c17d8e2): James's proxied-mail aliases already replaced with `<proxied-alias-redacted>`. The live box file still has those aliases and was **not** copied.
- Frozen parity baseline: `deal-db/new/2026-11-30/SUMMARY.md` (and INDEX, master, closest copies) under `baseline/2026-11-30/` on `appsumo-data`

The first shadow run should find **~0 new deals**, because today's catch-up already absorbed 503 new listings (87 main + 416 Radar). Changed-only or gone-list drift after 12:56 PM ET is reported as a warning, not a hard fail.

## Egress

`tools/bin/curl` wraps `/usr/bin/curl`: HTTPS GET/HEAD to `*.appsumo.com` only, no body/auth flags. A local CONNECT proxy refuses any other host, including redirect targets. Python `http.client` is similarly guarded. Denies fail the job. The egress log is in the run artifact (URLs only, no secrets).

## Auto-rollback / disable

- On a failed run the workflow resets the `appsumo-data` worktree to `DATA_PARENT` and does not push.
- If a commit was pushed and a later step in the same job failed, the job force-with-lease's the branch back to `DATA_PARENT`.
- To pause: set repo variable `APPSUMO_PREFILTER_SHADOW=false`. Do not delete the workflow file.

## Compare

`tools/compare_shadow.py` diffs the shadow INDEX, master tallies, `closest_to_buy.csv`, and `scores.json` hash against the frozen Nov 30 box baseline. When a later manual box run exists, point `--baseline-dir` at that run's SUMMARY/master/closest files.

## Go live (not yet)

After **3 clean shadow days** (scheduled or dispatched runs with `compare.ok` and no egress denies), hand a CTO diff of this repo (workflow + runner + compare) for review. Then, and only with James's OK if alerts or the dashboard are involved, flip a future LIVE flag. Routines stay paused until that decision. No box cron.


## v7 primary (Nov 30 2026)

James told AppSumo Watch (1:25 PM ET) to make v7 the scoring model. CTO review PASS (`command-center` `20db6280c0b07abe721f4646ce2d2144bf9c25b8`, see `bots/appsumo-watch/CTO_REVIEW-v7.md`).

The shadow job still runs the v6 prefilter pipeline, then re-ranks the updated v6 master with `score_v7.py` and writes `appsumo/reports/v7-master-scores.csv`. As of command-center `20db6280c0b07abe721f4646ce2d2144bf9c25b8`, deals that need a local runtime (desktop agent or local Chrome extension, e.g. ZeroWork, ChromePilot) get a `runtime_note` of `needs_local_runtime`; the label does not change the verdict (James t878u). `tools/compare_shadow.py` adds a v6-vs-v7 verdict diff. `budget_fit` never changes the verdict; no alerts are sent.

The 3-clean-day go-live clock **restarts** with v7 as primary. If the first v7 dispatch on Nov 30 counts as day 1, day 3 is about Dec 3 2026.
