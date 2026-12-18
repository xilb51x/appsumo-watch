# Changelog

## 2026-12-18 ~10:45 AM ET — Stop reading legacy v7 `scores`; upsert `scores_v8` in place

- **Why:** James approved two NCB storage cuts so the 18,128 legacy v7 `scores` rows and the historical `scores_v8` rows with `is_latest=0` can be archived. With `WRITE_V7_SCORES = False` the sync already wrote nothing to `scores`, but `core_tables()` still read all 18,128 rows every day. `scores_v8` still appended a new `(slug, run_id)` row whenever `score_sha` changed (9,044 rows across about 1,421 deals).
- **What changed:** `core_tables()` omits `scores` while `WRITE_V7_SCORES` is false, and the live sync calls it at read time, so a daily run never opens that table. `plan_v8()` keeps one current row per slug: when that row has an id and `score_sha` changes, it updates the row in place (`run_id`, `scored_at`, `score_sha`, and the other changed columns; `is_latest` stays true). A new slug is still a create. An unchanged `score_sha` is still a no-op, or a prefix repair. A latest row with no id still appends and clears `is_latest` on the old row, because there is no id to PUT. If the new `(slug, run_id)` is already stored on a different row, the current `run_id` is kept so the natural key stays unique. `apply_plan` matches the update on the old key and id, then the next dry-run is empty. `apply_tolerant` sends that update through the same truncation retries as a create.
- **Commit:** `110a381`. **Files:** pipeline/ncb_sync.py, pipeline/tests/test_ncb_sync.py, pipeline/schema/ncb-schema.md, README.md, docs/KNOWLEDGE_TRANSFER.md, CHANGELOG.md.
- **Tests:** pipeline 81/81. Fixture dry-run second pass 0 ops (first pass 37). No dashboard change, so no deploy.
- **Takes effect:** the next `appsumo-prefilter-shadow` run after merge. Archiving and clearing the old rows is a separate NCB step and is not done here.
- **Undo:** revert this commit. Setting `WRITE_V7_SCORES = True` also puts `scores` back on the read list and resumes v7 score writes.

## 2026-12-17 ET — Pin gitleaks and skip duplicate daily runs

- **What changed:** The three workflows that download gitleaks v8.30.1 check the linux x64 tarball against its official sha256 (`551f6fc83ea457d62a0d98237cbad105af8d557003051f41f3e7ca7b3f2470eb`) before unpacking. `appsumo-prefilter-shadow.yml` and `verify-api.yml` gained a `guard` job that skips the work when that workflow already completed a work job today (America/New_York). `verify-api.yml` also has a `verify-api` concurrency group (`cancel-in-progress: false`). Manual dispatch bypasses the guard with `force=true`; a non-empty prefilter `date` or either workflow's `commit_data=false` does too. On verify-api, `force=true` still re-verifies every deal. The guard compares `run_started_at` to midnight ET and reads job conclusions. It does not use the runs API `total_count`. A successful `shadow` job (prefilter) or `publish` job (verify-api) counts, unless its "Commit and push" step was skipped (`commit_data=false`). Verify shards alone do not count. A skipped kill-switch run does not. README keeps the current state line (`appsumo-data` mirrored to NCB by `pipeline/ncb_sync.py`) and no longer calls the dashboard passcode-gated; the site stays public with no sign-in.
- **Why:** The gitleaks URL was unpinned. GitHub cron and the Cloudflare `actions-dispatch` hub both fired the same slot, so the prefilter succeeded 16 times in Dec 1–7 instead of 7. James confirmed the dashboard stays open and must never be passcode-gated.
- **Files touched:** .github/workflows/appsumo-prefilter-shadow.yml, .github/workflows/verify-api.yml, .github/workflows/dashboard-ci.yml, .github/workflows/tests.yml (installs PyYAML 6.0.2 for the guard's workflow checks; the GitHub runner does not ship it), tools/idempotency_guard.py, tools/tests/test_idempotency_guard.py, README.md, CHANGELOG.md, docs/KNOWLEDGE_TRANSFER.md
- **Where it runs:** every scheduled or hub-dispatched prefilter and verify-api run. The guard fails open (checkout or Actions API error means the work runs). `APPSUMO_PREFILTER_SHADOW=false` / `APPSUMO_VERIFY_API=false` still no-op the whole workflow, including the guard.
- **How to undo:** git revert the merge commit (removes the checksum pin and the guard). To stop the scheduled work immediately without a revert, set `APPSUMO_PREFILTER_SHADOW=false` and/or `APPSUMO_VERIFY_API=false`. Those variables do not remove the gitleaks pin. Delete the variable or set it to any value other than `false` to resume. A second successful run the same ET day needs a manual dispatch with `force=true`.

## 2026-12-17 ~9:00 AM ET (CTO Bot): stopped saving the old v7 `scores` rows

- **Why:** James chose "Stop saving the old v7 scores instead" on Dec 16 12:01 PM ET (card t1183s4825). The NCB `778050_appsumo_watch.scores` table had 18,128 rows on Dec 17 (1,346 added by run 50042661365 that morning) and grows about 1,270 to 1,350 rows a day, heading for the 50,000-row page cap around mid-January.
- **What changed:** `pipeline/ncb_sync.py` has a new constant `WRITE_V7_SCORES = False`, and the v7 `scores` block in `plan_sync` now runs only when it is True (`if WRITE_V7_SCORES and slug in v7:`). The daily run and the investigate run no longer create or update `scores` rows, and no longer add v7 `verdict_change`/`score_change` events. Nothing is deleted: the existing `scores` rows stay. v7 scoring still runs and still feeds `deals` and `deal_details`. `scores_v8` (the current scoring the dashboard reads) is unchanged. The dashboard no longer reads `scores`, so no Netlify deploy.
- **Tests:** pipeline 74/74 (71 existing, with the v7-history tests run with the switch on, plus 3 new tests in `V7ScoresStopped`); dashboard 56/56. Dry-run plan on the appsumo-data snapshot with an empty state: before, 1,420 `scores` creates; after, 0 `scores` ops; all other tables identical.
- **Takes effect:** on the next `appsumo-prefilter-shadow` or `investigate` run after merge (workflows check out main).
- **Undo:** set `WRITE_V7_SCORES = True` in `pipeline/ncb_sync.py` (or revert this commit).

## 2026-12-16 4:20 PM ET: Owned tools catalog: 9 missing tools added, codes_count fixed, new license_status column

- **What changed**
  - `appsumo-data` `appsumo/capabilities.csv` (commit `cceea9c`): added 9 tools bought or set up in early December that were missing from the owned stack: Perfai Security, Masacp, PDF Suite Pro, ZORO Social, Toone, AnyOAuth, eBookWriter AI, AI SiteForger, SkilledCut. Rows copied from the command-center box copy, with secret-file paths and email notes removed. 138 rows now. Refunded tools (siift, remio) left out on purpose.
  - Bug fixed in `pipeline/ncb_sync.py`: `codes_count` counted `;` segments, so "1 total; 1 activated" became 2. New `parse_codes()` reads the leading total ("3 total; ...") and falls back to the old split only for plain code lists.
  - New NCB column `owned_tools.license_status` (VARCHAR 255): a short summary such as "2 redeemed" or "1 activated, 1 expired". Only the state words and counts are kept; code text is never copied (test `test_license_status_never_holds_code_text`).
  - NCB `778050_appsumo_watch.owned_tools` backfilled live on Dec 16: column added, 9 rows inserted (ids 130 to 138), `codes_count` and `license_status` corrected on ids 1 to 129. 138 rows, 178 codes total.
- **Files:** pipeline/ncb_sync.py, pipeline/tests/test_ncb_sync.py, pipeline/schema/ncb-schema.md, docs/KNOWLEDGE_TRANSFER.md, CHANGELOG.md.
- **Tests:** pipeline 71/71. No dashboard change, so no deploy.
- **Open items (need James):** `purchase_date`, `refund_by` and `usefulness_rerated` are empty for every row; 119 rows were last verified 2026-10-23; Fox Signals is owned but not in the CSV; duplicate empty NCB database `778050_appsumo_watch_1` (not touched, deleting it needs James's OK).

## 2026-12-16 ~9:25 AM ET — CTO-114: KT check of Claude's Dec 16 dashboard handoff (docs only)

- `docs/KNOWLEDGE_TRANSFER.md` section 10: added the CTO-114 check. Run `49786355703` (Dec 16 11:30 UTC) passed "Upsert snapshot to NCB" (1,444 ops). `deals.overview` is live. Open item: v7 `scores` 16,757 rows, growing ~1,270/day; prune or stop v7 writes before mid-January (prune needs James's OK).
- Docs only. No code, deploy or NCB data change. Undo: revert this commit.

## 2026-12-16 ET: Faster dashboard, compact mobile cards, bulk hide, newest-first sort, NCB sync fix

- **What changed**
  - Cards show the product first: AppSumo's tagline, a second line from the product overview, and "For: …". Below that is one compact line with the API badge, price and credit warning. Fonts, chips and buttons are smaller on phones.
  - The Hide button is replaced by a select box on each card. A bottom bar offers "Hide N" or "Unhide N". Cards disappear at once, and one request saves them all (`/api/hidden` accepts `slugs`).
  - Taps respond faster: `touch-action: manipulation`, the list dims at once while loading, lists read only the latest `scores_v8` rows, the deal view reads only that deal's rows, and there is a 60-second read cache.
  - Newest first is now the default sort; Best first is `sort=v8`.
  - Bug fixes:
    - A hidden deal that had a tagline came back on the next load (signature mismatch).
    - The daily NCB sync failed on Dec 15 because `scores` outgrew 30 pages. The cap is raised to 100.
  - New NCB column `deals.overview`, plus `product-facts-extra.json` for 329 newer deals (display only).
- **Files:** dashboard/public/{app.js,render.js,format.js,urlstate.js,styles.css}, dashboard/netlify/functions/{deals,deal,hidden}.mts, _shared/{ncb,product-facts,shape}.mts, _shared/product-facts-extra.json, pipeline/ncb_sync.py, pipeline/schema/ncb-schema.md, tools/check_dashboard_guardrails.py, tests, docs.
- **Tests:**
  - pipeline 69/69
  - dashboard 56/56
  - fixture dry-run second pass 0 ops
  - bundle scan 0
  - guardrails 0
  - Phone check: a bulk hide removed 2 cards in 36 ms, with 1 POST.
- **Merged and deployed (Dec 15 9:08 PM ET):** squash `1506a68` ([PR #43](https://github.com/xilb51x/appsumo-watch/pull/43)). One production deploy `6b21f2a36f38b4d5b1ee121b`: 5 assets changed, 8 functions, secret scan 0 matches. Rollback: republish `6b21a084e99ace83ca464a48`.
- **Open items:** v7 `scores` grows about 1,270 rows a day, so the new cap lasts about 4 weeks; prune it or stop writing v7. Some older deals show a tagline glued to the next sentence until the next daily scan fills `deals.tagline`.

## 2026-12-16 ET — Founder-answer watch on by default; `secret_key` reviewed

- **What changed:** `tools/run_shadow.sh` now runs `pipeline/qa_watch.py` unless repo variable `APPSUMO_QA_WATCH` is `false`. This session cannot reach GitHub's Actions settings, so we flipped the default instead of setting the variable. The step still never fails the run.
- **`scores_v8.secret_key` review:** a count-only query found 0 of 8,166 rows filled (no values read), and no code in the repo writes this column. It looks like an NCB platform column. Left in place; it can be dropped with James's OK.
- **Files:** tools/run_shadow.sh, .github/workflows/appsumo-prefilter-shadow.yml (comment only), README.md, docs/DASHBOARD.md, docs/KNOWLEDGE_TRANSFER.md, docs/dashboard/STATUS.md, CHANGELOG.md.
- **Tests:** pipeline unit tests and `bash -n`; CI runs on the PR. No dashboard change, so no deploy.
- **Open items:** the first live watch result comes after the next daily run (11:30 UTC). A second daily scan still needs James's OK.

## 2026-12-15 8:42 PM ET — Docs: README, dashboard runbook, KT and STATUS brought up to date

- **What changed:** documents the Dec 15 dashboard work (PR #37: AppSumo taglines on cards, collapsible deal view, Ask the founder, `pipeline/qa_watch.py`), the new NCB columns, live deploy `6b21a084e99ace83ca464a48` with rollback `6b1c364f46a1475c1b80a72a`, the `APPSUMO_QA_WATCH` variable, and James's standing merge/deploy approval.
  - README: fixed the stale "NCB is not used yet" line; added a Dashboard section and the `pipeline/` and `dashboard/` rows.
- **Files:** README.md, docs/DASHBOARD.md, docs/KNOWLEDGE_TRANSFER.md (new section 9, rules, rollback IDs, file map), docs/dashboard/STATUS.md, CHANGELOG.md.
- **Tests:** docs only; CI runs on the PR. No code change, no deploy.
- **Open items:** set `APPSUMO_QA_WATCH=true` (James/CTO); review the `secret_key` column in `scores_v8`.

## 2026-12-15 ET — Backfilled card taglines for the 148 newest deals

- **What changed:** NCB `778050_appsumo_watch.deals.tagline` filled for the 148 newest live deals (first seen Dec 10–15, e.g. Bussny, Intray, MetadataLab, CubeWP Sites). The text comes from AppSumo's public listing API (`card_description`): one `UPDATE … CASE` statement, 148 rows affected, verified by SELECT. Flowtiq was skipped because its listing text is refund boilerplate.
- **Why:** after deploy `6b21a084`, cards still showed the generic text because `tagline` was empty until the next daily scan. James saw no change on his phone.
- **Rest of the deals:** filled by the next daily scan (11:30 UTC). review_new.py now keeps `card_description` in seen.json, and ncb_sync writes it.
- **Files:** CHANGELOG.md only. No code change, no deploy.

## 2026-12-15 ET — Standing approval: Claude merges and deploys without asking

- **What changed:** CLAUDE.md workflow step 1 and the publish rule. James said on Dec 15: stop asking to merge or deploy; just get it done and update changelogs and code in GitHub. Claude now merges its own PRs once CI is green and runs the one verified Netlify deploy. Still unchanged: never buy anything, never sign up for paid plans, never retry a failed deploy back-to-back.
- **Also:** merged PR #38 (`e8893dc`), the CHANGELOG record of deploy `6b21a084e99ace83ca464a48`.
- **Files:** CLAUDE.md, CHANGELOG.md. No code change, no deploy.

## 2026-12-15 12:32 PM ET — Dashboard cards: show what each tool does (AppSumo tagline)

- **What changed:** cards now show AppSumo's own one-line description (e.g. Bussny: "Cold email that books meetings: AI finds, writes, warms up and sends") in place of generic text like "Intray is a hybrid tool."
  - `scripts/appsumo/deal-db/review_new.py`: seen.json listing records keep `card_description` from the esbrowse listing (already fetched daily, no extra requests).
  - `scripts/appsumo/deal-db/asdeal.py`: fills the existing `card_description` placeholder from the product page (`card_description`, else story `subheader`).
  - `pipeline/ncb_sync.py` + `pipeline/schema/ncb-schema.md`: new `deals.tagline` text column (listing first, then product page; max 300 chars, emails scrubbed).
  - Dashboard: `cardSummaryFor` prefers `deal.tagline`; `tagline` added to `DEAL_COLUMNS`; the Detail "What it does" uses it when the bundled product facts have none.
  - Hide signatures use the old (pre-tagline) summary, so hidden deals stay hidden.
- **Deal detail view (same PR, second commit):**
  - Every section opens and closes. What it does, What to buy and API integration start open; the rest start closed.
  - "What it does" splits AppSumo's glued headline ("…with AI Scattered tools…"), drops problem-statement openers, and drops `{{}} user(s)` template bullets.
  - Sections renamed: "Ways to earn with it" (was "Passive income / RTM ops angle") and "How the score was checked".
  - Files: dashboard/public/{render.js, format.js, styles.css}, dashboard/tests/frontend.test.mts.
- **Ask the founder (same PR, third commit):**
  - New deal-view section for deals whose API or credits are not confirmed. It shows a drafted question, a **Copy question** button and an **Ask on AppSumo** link to the product's public Questions page. James posts the question himself; nothing logs in or posts.
  - New `pipeline/qa_watch.py` reads the 5 newest public questions on up to 60 open Buy/Watch/Test deals a day (202 deals in the watch set today). Deals with a question still waiting on the founder go first. It keeps founder answers about API or credits in `appsumo/deal-db/qa-watch.json`.
  - `ncb_sync.py` mirrors those answers to the new `deal_details.qa_answers_json` column, and the dashboard shows them.
  - The daily run calls the watcher only when the new repo variable `APPSUMO_QA_WATCH` is exactly `true`. It is off by default and never fails the run.
  - Files: pipeline/qa_watch.py, pipeline/tests/test_qa_watch.py, pipeline/ncb_sync.py, pipeline/schema/ncb-schema.md, tools/run_shadow.sh, .github/workflows/appsumo-prefilter-shadow.yml (env line only), dashboard/public/{format.js, render.js, styles.css}, dashboard/netlify/functions/_shared/shape.mts, dashboard/tests/frontend.test.mts.
  - NCB: `ALTER TABLE deal_details ADD COLUMN qa_answers_json TEXT NULL` (additive). Undo: drop the column after reverting.
- **NCB:** ran `ALTER TABLE deals ADD COLUMN tagline TEXT NULL` on `778050_appsumo_watch` (additive, nullable). Undo: `ALTER TABLE deals DROP COLUMN tagline` after reverting this PR.
- **Tests:** pipeline 67/67 pass; dashboard 50/50 pass; fixture dry-run second pass 0 ops; bundle scan 0 hits; guardrails 0 hits; secret grep clean.
- **Merged and deployed (Dec 15 3:18 PM ET):** squash `8340782` (PR #37). One production deploy `6b21a084e99ace83ca464a48` (Netlify site appsumo-watch-dash): 3 assets changed, 8 functions, secret scan 0 matches. Rollback: republish `6b1c364f46a1475c1b80a72a`. Still to do: set repo variable `APPSUMO_QA_WATCH=true` (CTO/James) to turn on the daily founder-answer check. Taglines fill in on the next daily scan (11:30 UTC) after merge.
- **Open items:** the live `scores_v8` table has a column named `secret_key` (values not read); `778050_appsumo_watch_1` looks unused (not touched).

## 2026-12-14 ET — CTO-106: CLAUDE.md deploy-when-possible rule + GROK PROMPT handoff

## 2026-12-14 ET — CTO-106: CLAUDE.md now routes deploys to Grok CTO by default

## 2026-12-14 ET — CTO-106: added CLAUDE.md Claude offload/handoff rules

## 2026-12-10 1:44 PM ET — AppSumo Watch (AW-13/AW-14/AW-15: billing block, stalled runs, v6 scorer outage, Off Grid AI, KT backup)

- **What changed:** docs only. Added `docs/RUNBOOK-stalled-daily-run.md` (drafted on the open PR #30 branch, now added here), a Dec 10 status section in `docs/KNOWLEDGE_TRANSFER.md`, and this entry. No code, workflow, data or deploy change.
- **Why:** James asked for today's findings to be backed up in the repo (README, CHANGELOG, knowledge transfer) and as a KT bundle for the external drive.
- **Findings recorded:**
  1. GitHub Actions billing block: since Dec 7 7:38 PM ET, jobs on private repos were refused before starting ("recent account payments have failed or your spending limit needs to be increased"). Last good daily run before that: Dec 7 6:30 AM ET (47810771998). `xilb51x/appsumo-watch` was made public on Dec 10 (James's rule: only this repo is public). Catch-up run 48601145610 (dispatch, 12:09 PM ET) succeeded.
  2. v6 scorer outage: `score_new_v6.py` crashed since the Dec 1 run on missing `full-reassess/facts_A.jsonl` (box-only seed), logged only as a WARN. 239 of 1,114 live deals were unscored, including Off Grid AI. Fixed and merged in PR #31 (18:10 UTC = 1:10 PM ET, merge commit 4bf3c81). Backfill runs 48609399237 and 48611537019, verify run 48613080106 after the merge: all succeeded. Live deals missing from v8.2: 0.
  3. Off Grid AI: hand-audited v8.2 Watch 57.2, $34.99 lifetime, local-only, no AI key needed, API status `api` (local OpenAI-compatible server), overlap light.
  4. Open PRs: #30 (health check and runbook; its CI failed only because the jobs were refused by the billing block) and #29 (gitleaks pin, duplicate-run skip).
  5. NCB gap: the 12 scores_v8 gate columns are still not in NCB, so dashboard rows show null gate fields.
- **Files touched:** CHANGELOG.md, README.md, docs/KNOWLEDGE_TRANSFER.md, docs/RUNBOOK-stalled-daily-run.md
- **Where it runs:** nowhere; documentation only.
- **How to undo:** revert the merge commit of this docs PR.

## 2026-12-10 ET — AppSumo Watch (AW-14: v6 scorer crash left 239 live deals unscored, incl. Off Grid AI)

- **What changed:** `score_new_v6.py` no longer aborts when `full-reassess/facts_A.jsonl`, `facts_B.jsonl` or `reassess_ALL.csv` are missing (they are box-only seeds and were never on the `appsumo-data` branch); each deal is scored in its own try/except so one bad deal cannot stop the rest. `tools/run_shadow.sh` now prints a GitHub `::error::` annotation if the v6 scorer fails (it used to be a silent WARN with exit 0). New offline regression test `scripts/appsumo/v6/test_score_new_v6_missing_seeds.py` (fails on the old code, passes now), wired into `tests.yml`.
- **Why:** from the Dec 1 run on, any re-priced known deal sent `score_new_v6.py` into the seed-file read, which raised `FileNotFoundError`. prefilter only logged `WARN score_new_v6.py failed` and the run still showed green. The v6 master froze at Nov 30, so v7, v8.2, NCB and the dashboard never saw deals first seen after that (239 of 1,114 live deals, e.g. Off Grid AI).
- **Files touched:** scripts/appsumo/v6/score_new_v6.py, tools/run_shadow.sh, scripts/appsumo/v6/test_score_new_v6_missing_seeds.py (+ fixtures/off-grid-ai-page.json), .github/workflows/tests.yml
- **Also in this PR:** hand-audited v8.2 overrides for Off Grid AI (function tag, API status `api`, gates none_needed / light overlap) in overrides_v8.py, overrides_api_v8_2.py, overrides_gates_v8_2.py. Result Watch 57.2.
- **Where it runs:** GitHub Actions `appsumo-prefilter-shadow.yml` (daily 11:30 UTC).
- **How to undo:** git revert the squash commit.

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
