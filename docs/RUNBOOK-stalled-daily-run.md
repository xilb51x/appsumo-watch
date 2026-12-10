# Runbook: the daily AppSumo run did not happen

The daily scan + score + publish (`appsumo-prefilter-shadow.yml`) is fully deterministic. It has no LLM, Grok, or bot-routine step, and it needs no AI credits. A Grok usage cap cannot stop it.

## Triage (2 minutes, no AI)
1. `GH_TOKEN=... python3 tools/run_health.py` prints `healthy` or `stale` plus the cause:
   - `github-billing`: GitHub refused to start the job ("recent account payments have failed or your spending limit needs to be increased"). Jobs die in ~2 s with zero steps, so **no row reaches NCB and the dashboard Runs view just looks empty**. Fix: James opens github.com/settings/billing (Payment information and Budgets/Spending limit for Actions) and clears the failed payment or raises the limit. Nothing in the repo can fix this. It hits every private repo on the account, not just this one.
   - `pipeline-failure`: the job started and a step failed. Read the run log.
   - `no-runs`: neither the native cron nor the Cloudflare `actions-dispatch` hub fired.
2. Once fixed, dispatch one run: `gh workflow run appsumo-prefilter-shadow.yml -R xilb51x/appsumo-watch`. The pipeline snapshots the current deal set (it is not a per-day log), so one run catches up all missed days. The Runs view shows it after the NCB upsert step.

## Why Dec 8-10 2026 had no runs
First failure Dec 7 2026 7:38 PM ET (run 47955596192); last good run Dec 7 6:30 AM ET (47810771998). Every later job (schedule and hub dispatch) failed with the billing annotation above. Same failure hit grok-gatekeeper, box-backup and trading-system runs. Cause is account billing, not Grok credits.
