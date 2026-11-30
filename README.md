# appsumo-data

Data branch for the AppSumo Watch shadow prefilter. **Never merge this branch into main.**

- `appsumo/` — working state (`seen.json`, v6 master, scores.json, capabilities.csv, daily `deal-db/new/<date>/`)
- `baseline/2026-11-30/` — frozen box catch-up used by `tools/compare_shadow.py`
- `runs/<date>/<run_id>/` — manifests, egress logs, compare JSON
- `shadow/STATUS.json` — last run, enabled flag
- `SEED.md` — seed hashes and counts

Written only by `.github/workflows/appsumo-prefilter-shadow.yml` (or the initial seed commit). No secrets. No alerts.
