# Runbook: the daily AppSumo run did not happen

The daily scan + score + publish (`appsumo-prefilter-shadow.yml`) is deterministic. It has no LLM, Grok, or bot-routine step, and it needs no AI credits. A Grok usage cap cannot stop it.

## Triage (2 minutes, no AI)
1. Check the latest `appsumo-prefilter-shadow` runs in GitHub Actions. (PR #30 adds `tools/run_health.py`, which automates this; it is not on `main` yet.)
   - **GitHub billing block:** the job dies in about 2 s with zero steps and the annotation "recent account payments have failed or your spending limit needs to be increased". Nothing reaches the `appsumo-data` branch or NCB, so the dashboard Runs view just looks empty. It is an account billing issue, not the pipeline and not AI. It hits every private repo on the account.
   - **Pipeline failure:** the job started and a step failed. Read the run log.
   - **Silent scorer failure:** the run is green, but `prefilter.out` in the run artifact says `WARN score_new_v6.py failed`. Since PR #31 this also shows as a GitHub `::error::` annotation. The v6 master then stops updating and newer deals get no v7/v8.2 score.
   - **No runs:** neither the native cron nor the Cloudflare `actions-dispatch` hub fired.
2. Once fixed, dispatch one run: `gh workflow run appsumo-prefilter-shadow.yml -R xilb51x/appsumo-watch`. The pipeline snapshots the current deal set (it is not a per-day log), so one run catches up the missed days. The Runs view (`/api/runs`) shows it after the NCB upsert step.

## History
- Dec 8-10 2026: no runs. First failure Dec 7 7:38 PM ET (47955596192); last good run Dec 7 6:30 AM ET (47810771998). Cause: account billing block. This repo was made public Dec 10 so its Actions run free; catch-up run 48601145610 succeeded (12:09 PM ET).
- Dec 1-10 2026: runs were green but `score_new_v6.py` crashed every run, so 239 live deals had no score. Fixed in PR #31 (merged 1:10 PM ET Dec 10); backfill runs 48609399237 and 48611537019; verify run 48613080106.
