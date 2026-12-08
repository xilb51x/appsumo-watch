# appsumo-watch — knowledge transfer

_Last updated: 2026-12-08 ET (NCB line in README; same-day guard on the two scheduled workflows)_

Operator document for a reader with no prior chat. Written Dec 3, 2026 (America/New_York) by the Chief Migration Officer from this repo at `main` `0f1e25c`, GitHub workflow/variable state (read-only, Dec 3), and `migration-plan-2026-11-21/STATUS.md` in `xilb51x/box-backup-20261121`. Where this file and the code disagree, the code wins.

Companion docs: `README.md`, `SOURCE.md`, `docs/SHADOW.md`, `docs/DASHBOARD.md`, `docs/dashboard/`, `docs/dashboard-handoff/`.

## 1. Executive overview and architecture

| Piece | Where it actually lives |
|---|---|
| Repo | `xilb51x/appsumo-watch` (private). Daily AppSumo prefilter + scorers (v6, v7, v8.x) + dashboard. |
| Scheduled scoring | GitHub Actions `appsumo-prefilter-shadow.yml`, daily 11:30 UTC (6:30 AM EST). Runs `tools/run_shadow.sh` (allowlist proxy, egress guard, notifier env REFUSE list) → prefilter + v7 primary scorer + non-fatal v8.2 step, compares, commits state to branch `appsumo-data`, upserts NCB. |
| API verifier | `verify-api.yml`, daily 06:17 UTC, 4 shards; merges caches into `appsumo-data:appsumo/api-cache/` (the v8.2 scorer input). Stdlib only, no NCB writes. |
| State | Branch `appsumo-data` (`seen.json`, master CSVs, `scores.json`, `closest_to_buy.csv`, run manifests) and NCB `778050_appsumo_watch` (deals, deal_details, scores, scores_v8, price_history, events, owned_tools, runs). |
| Dashboard | Netlify site `appsumo-watch-dash` (`1117193e-2978-4377-ae41-28fbe02ad649`, Tea Daddy team), `https://appsumo-watch-dash.netlify.app`. Source `dashboard/` (static `public/` + `netlify/functions/`: deals, deal, events, owned, runs, investigate). Passcode removed Dec 1 (James `t919u`); `DASHBOARD_PASSCODE` stays set only to gate Investigate. |
| Script pin | v6/prefilter scripts are vendored from `xilb51x/command-center` `bots/appsumo-watch` (`scripts/`; do not edit in place). |

```
appsumo.com (GET only, allowlisted)
   |  verify-api.yml (06:17 UTC) -> appsumo-data:appsumo/api-cache/
   v
appsumo-prefilter-shadow.yml (11:30 UTC): prefilter -> v7 (primary) -> v8.2 -> compare
   |-> commit appsumo-data branch
   |-> NCB 778050_appsumo_watch (gated by APPSUMO_NCB_WRITE / APPSUMO_NCB_V8_WRITE)
   v
Netlify functions (read NCB) -> appsumo-watch-dash
```

## 2. Non-negotiable owner rules

- Owner: AppSumo Watch bot; CTO reviews merges (CTO-15). Alerts, gate_loop/inbox, Pushover, purchases, or dashboard go-live changes need James's direct OK (`t701u`). The four AppSumo Watch Grok routines stay paused.
- Nothing is purchased. Network is allow-listed to `*.appsumo.com` (verifier also reads vendor sites) — GET/HEAD only.
- Disable, never delete: repo variables `APPSUMO_PREFILTER_SHADOW=false` / `APPSUMO_VERIFY_API=false` no-op the workflows.
- Do not touch the CTO's active branch `fix/mobile-ui-audit`.

## 3. Live hosts, schedules, and state

| Workflow | Trigger | Gate / state (Dec 3) |
|---|---|---|
| `appsumo-prefilter-shadow.yml` | `30 11 * * *` UTC + dispatch | runs unless `APPSUMO_PREFILTER_SHADOW == 'false'` (unset → runs). NCB writes on: `APPSUMO_NCB_WRITE=true`, `APPSUMO_NCB_V8_WRITE=true`, `APPSUMO_NCB_V8_API=true`, `APPSUMO_V8_MODEL=v8.2`. |
| `verify-api.yml` | `17 6 * * *` UTC + dispatch | runs unless `APPSUMO_VERIFY_API == 'false'` (unset → runs). |
| `investigate.yml` | dispatch (from `POST /api/investigate`) | fail-closed on `APPSUMO_INVESTIGATE_ENABLED` (unset → off). |
| `tests.yml` | push to `main`, PRs, dispatch | unit tests. |
| `dashboard-ci.yml` | push to `main` on `pipeline/**`, `dashboard/**`, guard tools, dashboard/investigate workflow files; PRs | dashboard checks. |

Note: GitHub dropped the native cron once (Dec 1); a Cloudflare `actions-dispatch` hub kick backs up the 11:30 UTC slot. As of Dec 8 2026, `appsumo-prefilter-shadow.yml` and `verify-api.yml` skip when that workflow's work already succeeded the same America/New_York day (fail open on Actions API errors). `force=true` on a manual dispatch runs anyway. A kill-switch no-op does not count, and neither does a `commit_data=false` dry run.

## 4. Secrets (names and paths only — never values)

- Actions secrets: `NCB_INSTANCE`, `NCB_SECRET_KEY` (instance `778050_appsumo_watch`).
- Netlify site env (names): `NCB_INSTANCE`, `NCB_SECRET_KEY`, `DASHBOARD_PASSCODE`; optional `DASHBOARD_ALLOW_ANON`, `GH_DISPATCH_TOKEN` (not set, so Investigate stays off).
- Box file: `/workspace/.secrets/ncb_appsumo_watch.env`.

## 5. Directory and file map

| Path | Contents |
|---|---|
| `scripts/` | Vendored pipeline (pinned copy). Do not edit in place. |
| `tools/` | `run_shadow.sh`, `run_v7.py`, `run_v8.py`, `compare_shadow.py`, `allowlist_proxy.py`, `egress_http.py`, `merge_api_cache.py`, guardrail + bundle scanners, `report_gitleaks.py`. |
| `pipeline/` | `ncb_sync.py`, `backfill_from_branch.py`, `fetch_one_deal.py`, `investigate_run.sh`, `schema/`, tests. |
| `dashboard/` | Netlify site: `public/`, `netlify/functions/`, `netlify.toml`, tests. |
| `docs/` | Shadow, dashboard, handoff docs, this file. |

## 6. Runbooks and rollback

- **Pause scoring:** `gh variable set APPSUMO_PREFILTER_SHADOW -R xilb51x/appsumo-watch -b false`. Stop NCB writes: `APPSUMO_NCB_WRITE=false` (and `APPSUMO_NCB_V8_WRITE=false`).
- **Dashboard rollback:** republish a previous production deploy in Netlify (site `appsumo-watch-dash`). Recent: `6b1061f5264d06b2cc56bc38` (live), rollback target `6b0f28a3d6bba8dc9eb5e095` (STATUS Dec 2). Deploys are one-shot CLI uploads (`netlify deploy --prod` from `dashboard/`); no retries.
- **Code:** revert the merge commit on `main` via PR.

## 7. Current status (Dec 3, 2026) and known gotchas

- CTO-15 go-live review (Dec 3): three clean scheduled shadow days, verdict **READY FOR CUTOVER**; no alert/inbox/Pushover/dashboard changes made. Cutover still needs James's OK.
- NCB `778050_appsumo_watch` has been live since Nov 30 (backfill). README matches this; writes stay gated by `APPSUMO_NCB_WRITE`.
- **Netlify:** the site is **not git-linked** (`build_settings` empty per STATUS Nov 30/Dec 1); merges never deploy by themselves. `dashboard/netlify.toml` also has an `ignore` rule that skips builds when `dashboard/` did not change, so a docs-only merge would skip even if a link were added later.
- A docs-only merge to `main` triggers `tests.yml` (push to `main`, no path filter) but not `dashboard-ci.yml` (path-filtered).

### Pre-merge checklist

- [ ] `gitleaks` 0 findings; `tools/check_dashboard_guardrails.py` and bundle scan pass for dashboard changes.
- [ ] No notifier / gate_loop / purchase path added.
- [ ] PR is open; `main` untouched until review; no Netlify deploy from a docs PR.

### v8.2 cost / plan-lock gates (Dec 5, 2026)

- Scorer `scripts/appsumo/v8/score_v8_2.py` now applies three hard gates after the hand audit (`cost_lock_gates.py`, hand-verified records in `overrides_gates_v8_2.py`): AI-key cost (BYOK-required caps Watch, or Skip when the tool adds little else), feature/plan lock (core feature not in the lifetime deal caps Watch), heavy overlap with owned tools caps Watch. An unverified gate caps Buy/Test at Watch. Spec: `scripts/appsumo/v8/SPEC-v8.2-cost-lock-gates.md`. Dossier section 7 "Hidden costs & plan locks"; `build_dossier.py --write-gates-cache` persists verified records.
- NCB: the 12 gate columns (`pipeline/schema/ncb-scores-v8-2-gate-columns.md`) are optional. `ncb_sync.py` writes them only when repo var `APPSUMO_NCB_V8_GATES=true`, after they are added in the NCB UI (no schema API). Until then verdict and reasons still reach the dashboard through `v8_verdict` and `why`.
- Daily GitHub run: `tools/run_shadow.sh` copies `appsumo/v8/gates-verified-cache.json` from the `appsumo-data` branch (the rsync excludes `v8/`) and sets `APPSUMO_GATES_CACHE`. Records in that file were written by `build_dossier.py --write-gates-cache` only when both the AI-key gate and the plan-lock crawl resolved (at least two vendor pages, or a hand override in `overrides_gates_v8_2.py`). A missing file, or a deal with no record, stays pending and caps Buy/Test at Watch. Rebuild the cache for new Buy/Test-band deals; do not mark a record verified without deal-page or vendor-page evidence.
- Vendor crawl (`cost_lock_gates.crawl_gate_pages` and `build_dossier.vendor_pages`) tries `https://` first and falls back to `http://` only when the https home page is not HTTP 200. Stored deal JSON is sometimes `http://`, which returned 500 on several vendors during the Dec 5 cache build.
- Rollback: revert the merge commit; NCB re-score backup path and Netlify rollback deploy ID are in the Dec 5 `STATUS` entry of the CTO log.
