# CTO review: AppSumo scoring v8.1 (Dec 1 2026)

James approved v8.1 directly in the AppSumo Watch chat (Dec 1, 2:04 PM ET: "both and re evalaute dashboard scoring model and update cards for products"). Source: `/workspace/appsumo/v8/` on the box (SPEC, score/taxonomy/overrides, make_backtest). v7 and v6 stay in place; v8.1 is added beside them.

## Verdict: PASS with three fixes (applied in this commit)

1. **Runtime is label-only (James t878u, Nov 30: "no dont skip those i want to see them all").** The box draft capped `local_only` and `browser_extension` at Skip, capped ROUTE at 1, and zeroed PASSIVE (hybrid -0.5). That re-introduced the auto-Skip James reverted for v7. `RUNTIME_LABEL_ONLY = True` now keeps `runtime_model` as a label and adds a `LABEL runtime ...` note to `why`. The old penalty code stays behind the flag (superseded, not deleted). SPEC §2 lines on runtime penalties are superseded by this.
2. **Determinism.** The `FLAG route evidence conflicts` note joined a Python set, so `why` text changed between runs (9 rows differed run to run). It is sorted now. Two runs with different `PYTHONHASHSEED` are byte-identical.
3. **Inactive owned rows.** `load_owned()` dropped 36 inactive/expired `capabilities.csv` rows from the overlap check, but `owned_slugs()` (the Owned verdict) used a looser rule. Both now use the same rule. No verdict changed on today's data.

Also: paths are env-overridable (`APPSUMO_ROOT`, `APPSUMO_V7_CSV`, `APPSUMO_V8_CATALOG_OUT`, `APPSUMO_V8_DATE`, `APPSUMO_V8_OUT`, `APPSUMO_V8_CART_DIR`) and `main(run_cart=False)` skips the 23-deal cart backtest, so GitHub Actions runs this file unmodified. Defaults keep the box layout.

## Checks
- `python3 test_v8.py`: 6/6 (runtime never changes lenses/score/verdict; conflict flags sorted; inactive rows excluded from overlap and Owned; no network/AI imports or hosts; per-function cap).
- Zero AI calls: no network, subprocess or model-SDK imports in any v8 file.
- Secret hygiene: no keys or emails in code; reads `capabilities.csv` name/feature/limit/gotcha columns only. Gitleaks clean.
- Regression vs the box draft on the same inputs (capabilities.csv as of 2:16 PM ET Dec 1, 129 rows, 36 excluded): 96 of 1,028 catalog rows and 4 of 23 cart rows changed, **all** with runtime hybrid/local_only/browser_extension. Zero cloud-runtime rows changed; zero other columns changed.
- Nov 30 catalog (1,028 deals), v8.1: Buy 3 / Test 4 / Verify 189 / Watch 550 / Owned 23 / Skip 259. (SPEC §7 numbers are from v8.0 and an older owned stack.)
- ZeroWork Watch 70.9 (local_only label), ChromePilot labeled browser_extension, both visible, neither auto-Skipped.

## Rollout
v8.1 runs as an extra column in `xilb51x/appsumo-watch` `appsumo-prefilter-shadow` (writes `reports/v8-master-scores.csv` on `appsumo-data`). v7 stays the NCB/parity scorer until the NCB `scores_v8` table exists (NCB tables/columns are made in its web UI only).
