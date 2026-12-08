# Changelog

## 2026-12-08 ET — Pin gitleaks, correct NCB status, skip duplicate daily runs

- **What changed:** The three workflows that download gitleaks v8.30.1 check the linux x64 tarball against its official sha256 (`551f6fc83ea457d62a0d98237cbad105af8d557003051f41f3e7ca7b3f2470eb`) before unpacking. README now says state is the `appsumo-data` branch plus NCB `778050_appsumo_watch` (live since Nov 30 2026; writes still require `APPSUMO_NCB_WRITE=true`). `appsumo-prefilter-shadow.yml` and `verify-api.yml` gained a `guard` job that skips the work when that workflow already completed a work job today (America/New_York). `verify-api.yml` also has a `verify-api` concurrency group (`cancel-in-progress: false`). Manual dispatch bypasses the guard with `force=true`; a non-empty prefilter `date` or either workflow's `commit_data=false` does too. On verify-api, `force=true` still re-verifies every deal. The guard compares `run_started_at` to midnight ET and reads job conclusions. It does not use the runs API `total_count`. A successful `shadow` job (prefilter) or `publish` job (verify-api) counts, unless its "Commit and push" step was skipped (`commit_data=false`). Verify shards alone do not count. A skipped kill-switch run does not.
- **Why:** The gitleaks URL was unpinned. README said NCB was unused after NCB had been live since Nov 30. GitHub cron and the Cloudflare `actions-dispatch` hub both fired the same slot, so the prefilter succeeded 16 times in Dec 1–7 instead of 7.
- **Files touched:** .github/workflows/appsumo-prefilter-shadow.yml, .github/workflows/verify-api.yml, .github/workflows/dashboard-ci.yml, .github/workflows/tests.yml, tools/idempotency_guard.py, tools/tests/test_idempotency_guard.py, README.md, CHANGELOG.md, docs/KNOWLEDGE_TRANSFER.md
- **Where it runs:** every scheduled or hub-dispatched prefilter and verify-api run. The guard fails open (checkout or Actions API error means the work runs). `APPSUMO_PREFILTER_SHADOW=false` / `APPSUMO_VERIFY_API=false` still no-op the whole workflow, including the guard.
- **How to undo:** git revert the merge commit (removes the checksum pin, the guard, and the README correction). To stop the scheduled work immediately without a revert, set `APPSUMO_PREFILTER_SHADOW=false` and/or `APPSUMO_VERIFY_API=false`. Those variables do not remove the gitleaks pin. Delete the variable or set it to any value other than `false` to resume. A second successful run the same ET day needs a manual dispatch with `force=true`.


## 2026-12-05 ET — CTO (vendor crawl tries https first)

- **What changed:** `cost_lock_gates.crawl_gate_pages` and `build_dossier.vendor_pages` now try `https://` first and only fall back to `http://` if the https home page is not HTTP 200. Stored deal JSON sometimes has `http://`, and those hosts were returning 500 to plaintext HTTP (lunacal.ai, adaptlypost.com, and others).
- **Why:** The Dec 5 Buy/Test-band dossier run left several deals unverified because the crawler followed the stored http:// URL and never tried https://.
- **Files touched:** scripts/appsumo/v8/cost_lock_gates.py, scripts/appsumo/v8/build_dossier.py, scripts/appsumo/v8/test_gates_v8_2.py
- **Where it runs:** only when someone runs `build_dossier.py` (or `crawl_gate_pages`) on the box; the daily GitHub scorer does not crawl vendor sites.
- **How to undo:** git revert the squash commit.


## 2026-12-05 ET — CTO (point the daily run at gates-verified-cache.json)

- **What changed:** `tools/run_shadow.sh` now copies `appsumo/v8/gates-verified-cache.json` from the data branch into `/workspace/appsumo/v8/` (that folder is excluded from the rsync) and sets `APPSUMO_GATES_CACHE` to it. Also fixes `_load_gate_cache` in `score_v8_2.py`, which only accepted a `{records: ...}` wrapper and ignored the flat `{slug: record}` file `build_dossier.py --write-gates-cache` actually writes. Deals with no verified record stay pending and cap at Watch.
- **Why:** After the cost/plan-lock gates (PR #23), any Buy/Test without a hand override or a cache record was capped at Watch on the daily GitHub run (example: mycatalog). The cache is produced by `build_dossier.py --write-gates-cache` and lives on `appsumo-data`.
- **Files touched:** tools/run_shadow.sh, scripts/appsumo/v8/score_v8_2.py, scripts/appsumo/v8/test_gates_v8_2.py, docs/KNOWLEDGE_TRANSFER.md, CHANGELOG.md
- **Where it runs:** GitHub Actions `appsumo-prefilter-shadow.yml` (daily 11:30 UTC). No NCB or Netlify change in this PR.
- **How to undo:** git revert the squash commit; the next run ignores a missing cache file and caps unverified Buy/Test at Watch again.


## 2026-12-05 ET — CTO (dossiers with section 7 for the dashboard)

- **What changed:** Rebuilt four static dossiers with the new "7. Hidden costs & plan locks" section (more-good-reviews, pin-generator, sticker-mule-pro, new rival-ads) and updated dossiers/index.json. The Structura dossier is not shipped because its text names AI providers, which the dashboard guardrail (test 6) bans in dashboard/.
- **Why:** The v8.2 gates (PR #23) add this section; the Detail sheet links these files.
- **Files touched:** dashboard/public/dossiers/*.md, dashboard/public/dossiers/index.json
- **Where it runs:** Netlify site appsumo-watch-dash (static files, one production deploy); no function or scoring change
- **How to undo:** git revert the squash commit and republish the previous production deploy (rollback ID in the Dec 5 STATUS entry)

## 2026-12-05 ET — AppSumo Watch + CTO (feat/cost-lock-gates, merged by CTO; James approved Dec 4)

- **What changed:** v8.2 scoring gets three hard gates before any Buy/Test: AI-key cost (BYOK-only = cap Watch, or Skip when it adds nothing else), feature/plan lock (core feature on a different plan = cap Watch), owned overlap (heavy = cap Watch). Adds dossier section "7. Hidden costs & plan locks", `build_dossier.py --write-gates-cache`, 12 new CSV columns, tests and a Structura fixture.
- **Why:** Structura was bought as Test 75.3 although its lifetime deal needs a separately billed OpenAI/Claude/Gemini API key and its Assistant access is Cloud-plan only
- **Files touched:** pipeline/ncb_sync.py (+ test_ncb_sync.py), .gitignore, scripts/appsumo/v8/{cost_lock_gates,overrides_gates_v8_2,score_v8_2,verify_deal,build_dossier,test_gates_v8_2,test_v8_2}.py, fixtures/structura-2026-12-04.json, SPEC-v8.2-cost-lock-gates.md, pipeline/schema/ncb-scores-v8-2-gate-columns.md (proposed only), .github/workflows/tests.yml
- **Where it runs:** the scheduled v8.2 scorer step (scripts/appsumo/v8/score_v8_2.py); it reads $APPSUMO_ROOT/v8/gates-verified-cache.json (or $APPSUMO_GATES_CACHE) when present. A Buy/Test with no verified gate record is capped at Watch by design. pipeline/ncb_sync.py can write the 12 gate columns, but only when repo var APPSUMO_NCB_V8_GATES=true (unset = off) after the columns are added in the NCB UI; until then the cap and plain-English reasons reach NCB/the dashboard through v8_verdict and why. Also adds dashboard/.netlify/ to .gitignore
- **How to undo:** git revert the squash commit of the PR; delete gates-verified-cache.json if created; NCB rows: re-apply the pre-write backup recorded in docs/KNOWLEDGE_TRANSFER.md section 7 (or let the next run rewrite after revert); dashboard: republish the rollback deploy

## 2026-12-04 12:27 ET — CTO Assistant 1

- **What changed:** Add CHANGELOG.md to adopt the change-backup-and-kt standard (docs only)
- **Why:** CTO rollout of change-backup-and-kt across xilb51x repos; docs/KNOWLEDGE_TRANSFER.md and README link already present, only CHANGELOG was missing
- **Files touched:** (none)
- **Where it runs:** unchanged: no runtime, workflow or code change (see docs/KNOWLEDGE_TRANSFER.md)
- **How to undo:** git revert the squash commit of this PR; no runtime effect
