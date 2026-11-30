# AppSumo Watch: zero-context knowledge transfer (Nov 30 2026)

For any AI or person taking over. Facts were checked on Nov 30 2026, about 2:20 PM ET, unless marked **[UNVERIFIED]** or **[PLANNED]**. This folder **adds to** the earlier offloads. It doesn't replace them:
- Full Nov 12 offload, with 5 sections, restore test and secrets index (names only): `/workspace/appsumo-watch-offload-20261112/` (start with its `README.md`). Merged to GitHub `xilb51x/command-center` under `bots/appsumo-watch/` (latest folder commit `20db628`, Nov 30).
- Shadow-job design: `xilb51x/appsumo-watch:docs/SHADOW.md`.

## 1. What AppSumo Watch does
It watches every new AppSumo lifetime deal (main catalog and Radar/Labs). It scores each one with a **deterministic model (v7, no AI)** for how useful it would be to James's bots and side projects, and labels it **Buy, Watch or Skip**. It **never buys.** Money decisions go to the CFO or Budget Manager, and anything over $100 needs CEO sign-off.

## 2. Architecture: box runs nothing
| Layer | Where | Status |
|---|---|---|
| Daily scan and score | GitHub Actions `xilb51x/appsumo-watch` → `.github/workflows/appsumo-prefilter-shadow.yml`, cron `30 11 * * *` UTC (6:30 AM EST), plus `workflow_dispatch` | **Shadow mode.** v7 primary, v6 alongside. Go-live after 3 clean days and CTO review, about Dec 3 2026. Today's runs were manual dispatches (latest `46492185822`, 2:09 PM ET, success). The scheduled cron hadn't fired yet when I checked, because the workflow was created at 1:10 PM ET today. |
| State | Git branch `appsumo-data` of that repo: `seen.json`, `scores.json`, `raw/`, `new/<date>/`, `reports/v6-master-scores.csv`, `reports/v7-master-scores.csv`, `capabilities.csv` (aliases redacted), `runs/`, `shadow/STATUS.json` | Live |
| Structured storage | NoCodeBackend (NCB), suggested instance `appsumo_watch`, tables `deals`, `scores`, `price_history`, `events`, `owned_tools`, `runs` | **[PLANNED]**. Not created. See `MIGRATION-CHECKLIST.md` |
| Dashboard | Netlify static site plus Functions (server-side NCB proxy) | **[PLANNED]**. Build spec in `PROMPT-claude-dashboard.md` |
| On-demand page checks | `investigate.yml` workflow_dispatch first. Notte Function or BrowserAct only as a flagged fallback | **[PLANNED]** |
| Older v6 cloud jobs | `closest_to_buy` and `appsumo_autoscore` in `xilb51x/box-data-mirror` (`box-live.yml`). Outputs are copied to box paths by the CTO's shared puller `cloud_live_pull` | Running. These duplicate the new pipeline and should be retired (CTO) |
| Grok box | Nothing AppSumo-specific is scheduled. See `AUDIT-2026-11-30.md` | Verified |
| Grok routines | 4 AppSumo Watch routines | Paused. Stay paused until the cloud job is live |

Data sources are public, with no login, cookie or key:
- `https://appsumo.com/api/v2/deals/esbrowse/?sort=latest&per_page=50&page=N` (main)
- `...esbrowse/?is_labs=true&type=lifetime-deal` (Radar)
- `https://appsumo.com/products/<slug>/` `__NEXT_DATA__` JSON (detail)

The Actions egress guard allows only `*.appsumo.com`.

## 3. Where everything lives
- **Code:** `xilb51x/appsumo-watch` `main` (`scripts/appsumo/deal-db/`, `v6/`, `v7/`; `tools/run_shadow.sh`, `run_v7.py`, `compare_shadow.py`). The box copy is `/workspace/appsumo/` (v7 at `/workspace/appsumo/v7/score_v7.py`). The box copy is a reference only and should not be run on a schedule.
- **Latest v7 results:** `appsumo-data:appsumo/reports/v7-master-scores.csv`. The box proposal file is `/workspace/appsumo/reports/v7-proposal-2026-11-30.csv` (1,029 deals: 8 Buy, 398 Watch, 623 Skip as of the Nov 30 re-rank; see `/workspace/appsumo/v7/SUMMARY.md`).
- **Corrected tool-gap report:** `/workspace/appsumo/reports/gap-picks-2026-11-30.md`. Every number there carries a source label.
- **Secret names** (values never in docs): GitHub Actions `NCB_INSTANCE` and `NCB_SECRET_KEY` [PLANNED]; Netlify env `NCB_INSTANCE`, `NCB_READ_KEY` and `GH_DISPATCH_TOKEN` [PLANNED]; optional `NOTTE_API_KEY` and `BROWSERACT_API_KEY`. The current shadow job needs **no** secrets.

## 4. The v7 model in one screen
Seven 0–5 lenses feed three horizons:

| Lens | Measures |
|---|---|
| ROUTE | whether a bot can drive it |
| PRODUCE | sellable output |
| GAP | new capability compared with owned tools |
| PASSIVE | how passive it is |
| PROOF | AppSumo rating and review count |
| RISK | refund window |
| BREADTH | how many bots gain |

- H90 = .45 ROUTE + .30 GAP + .25 RISK
- H12 = .40 PRODUCE + .35 PASSIVE + .25 GAP
- H36 = .35 PRODUCE + .40 PROOF + .25 BREADTH
- v7 = .30 H90 + .40 H12 + .30 H36 (×.85 plus .15 × CBDO hand review when one exists)

Grades: Buy-quality 70 or more, Watch 50–69.9, otherwise Skip. Then caps apply (`verdict_basis`): no route, ended or NO-GO gives Skip. Browser-only, non-refundable, or already covered by owned tools caps at Watch. Only the top 3 per theme keep Buy. `budget_fit` and `runtime_note` (`needs_local_runtime`) are labels that **never** change the verdict. Why v7 replaced v6: `scripts/appsumo/v7/DIAGNOSIS-2026-11-30.md`. James approved v7 as the model on Nov 30, and the CTO review passed (`command-center` `4f799d0` / `20db628`). A v7 Buy means it deserves a real look, not that it should be bought.

## 5. Rules
1. Nothing runs on the Grok box or James's PC. Runtime is GitHub Actions, Netlify, NCB, Notte or BrowserAct.
2. No AI calls in the pipeline. Keep Grok usage to a minimum.
3. Never buy. Never open product or purchase-list CSVs or secrets files. Never print secrets.
4. No alerts or notifications without James's direct OK (t701u).
5. No direct commits to `main`. PRs only, and **the CTO merges.**
6. Check every number against its source before reporting it, and label anything unverified.
7. Disable, never delete. Use repo variable `APPSUMO_PREFILTER_SHADOW=false` to pause the scan.

## 6. Owners
| Who | Owns |
|---|---|
| **James** | Approvals: dashboard, keys, spend, alerts |
| **Chief Technology Officer (Grok bot)** | Repos, workflows, reviews and merges, box scheduler, NCB and Netlify setup |
| **AppSumo Watch (Grok bot)** | Model logic (v7), data questions, these docs |
| **CFO / Budget Manager** | Any purchase decision |
| **Claude Code** | Builds the dashboard per `PROMPT-claude-dashboard.md`, coordinated via `PROMPT-grok-bridge-claude-code.md` |

## 7. Restore from zero
1. Clone `xilb51x/appsumo-watch`. The scripts are on `main` and the state is on `appsumo-data`.
2. Run the workflow `appsumo-prefilter-shadow` with `workflow_dispatch` and `commit_data=false` for a dry check. It needs no secrets.
3. If `appsumo-data` is lost, re-seed from the Nov 30 baseline (`baseline/2026-11-30/`) or from the Nov 12 offload's `data/` folder. Steps are in `/workspace/appsumo-watch-offload-20261112/README.md`.
4. Once NCB exists, run `pipeline/backfill_from_branch.py` [PLANNED] to rebuild the tables from the branch.
5. Never restore by adding a box job.

## Files in this folder
`PROMPT-claude-dashboard.md`, `PROMPT-grok-bridge-claude-code.md`, `MIGRATION-CHECKLIST.md`, `AUDIT-2026-11-30.md`, `README.md`.
