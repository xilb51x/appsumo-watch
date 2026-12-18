# appsumo-watch — knowledge transfer

_Last updated: 2026-12-18 ~10:45 AM ET (`scores` dropped from the daily NCB read; `scores_v8` upserts in place). Prior update 2026-12-17 ET (same-day guard on `appsumo-prefilter-shadow.yml` and `verify-api.yml`)._

Operator document for a reader with no prior chat. Written Dec 3, 2026 (America/New_York) by the Chief Migration Officer from this repo at `main` `0f1e25c`, GitHub workflow/variable state (read-only, Dec 3), and `migration-plan-2026-11-21/STATUS.md` in `xilb51x/box-backup-20261121`. Where this file and the code disagree, the code wins.

Companion docs: `README.md`, `SOURCE.md`, `docs/SHADOW.md`, `docs/DASHBOARD.md`, `docs/dashboard/`, `docs/dashboard-handoff/`.

## 1. Executive overview and architecture

| Piece | Where it actually lives |
|---|---|
| Repo | `xilb51x/appsumo-watch` (public since Dec 10 2026, so GitHub Actions runs free; it is the only public repo, by James's rule). Daily AppSumo prefilter + scorers (v6, v7, v8.x) + dashboard. |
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
- Standing approval (James, Dec 15 2026; see `CLAUDE.md`): Claude merges its own PRs once CI is green and runs one verified Netlify deploy without asking. Still never: buying, paid plans, back-to-back deploy retries, AppSumo login or posting automation.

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
| `pipeline/` | `ncb_sync.py`, `qa_watch.py`, `backfill_from_branch.py`, `fetch_one_deal.py`, `investigate_run.sh`, `schema/`, tests. |
| `dashboard/` | Netlify site: `public/`, `netlify/functions/`, `netlify.toml`, tests. |
| `docs/` | Shadow, dashboard, handoff docs, this file. |

## 6. Runbooks and rollback

- **Pause scoring:** `gh variable set APPSUMO_PREFILTER_SHADOW -R xilb51x/appsumo-watch -b false`. Stop NCB writes: `APPSUMO_NCB_WRITE=false` (and `APPSUMO_NCB_V8_WRITE=false`).
- **Dashboard rollback:** republish a previous production deploy in Netlify (site `appsumo-watch-dash`). Live: `6b21a084e99ace83ca464a48` (Dec 15, PR #37). Rollback target: `6b1c364f46a1475c1b80a72a`. Deploys are one-shot CLI uploads (`netlify deploy --prod` from `dashboard/`); no retries.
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

## 8. Status Dec 10, 2026 (America/New_York) — AppSumo Watch

**Visibility.** The repo is public (Dec 10). Do not commit personal data (personal emails, account numbers, income or health details, addresses) or any secret value; secret names only. Run gitleaks before every push.

**Incident 1: no daily runs Dec 8-10 (billing block).** GitHub refused to start jobs on private repos from Dec 7 7:38 PM ET: annotation "recent account payments have failed or your spending limit needs to be increased". Jobs ended in about 2 s with zero steps, so no row reached NCB and the Runs view was empty. The pipeline is deterministic (no Grok or AI step), so a Grok usage cap is not the cause. Fix: the repo was made public on Dec 10. Catch-up run 48601145610 (12:09 PM ET) succeeded. Runbook: `docs/RUNBOOK-stalled-daily-run.md`.

**Incident 2: green runs that scored nothing (Dec 1-10).** `score_new_v6.py` raised `FileNotFoundError` on `full-reassess/facts_A.jsonl` (a box-only seed, absent from `appsumo-data`) whenever a known deal was re-priced. prefilter only printed `WARN score_new_v6.py failed` and exited 0. The v6 master froze at Nov 30, so v7, v8.2, NCB and the dashboard never saw deals first seen after that: 239 of 1,114 live deals (32 main listing, 207 Radar-only), for example Off Grid AI. PR #31 (merged 1:10 PM ET, 4bf3c81) makes the scorer tolerate missing seed files and isolate per-deal failures, and makes `run_shadow.sh` print a GitHub `::error::` annotation when the v6 scorer fails. Backfill runs 48609399237 and 48611537019 and verify run 48613080106 (after the merge) succeeded. Live deals missing from v8.2 afterwards: 0.

**Off Grid AI (hand audit Dec 10).** v8.2 **Watch 57.2**, $34.99 lifetime ("Pro lifetime", 5 devices, 60-day refund). It is a private AI app that runs on your own computer and phone (chat, dictation, meeting notes, memory, image and video generation). No AI key is needed (`ai_key_requirement` none_needed). API status `api`: the desktop app serves a local OpenAI-compatible server at `127.0.0.1:7878/v1`, which a cloud bot cannot call. Overlap is light (owned meeting-notes tools). It is capped at Watch because it is local-only with no bot route.

**Open PRs.** #30: stalled-run health check `tools/run_health.py` and the runbook. Its CI failed only because the billing block refused the jobs, so re-run CI on it. #29: gitleaks pin, duplicate-run skip.

**NCB gap.** The 12 scores_v8 gate columns (`pipeline/schema/ncb-scores-v8-2-gate-columns.md`) are still not added in the NCB UI, and repo var `APPSUMO_NCB_V8_GATES` is not set. Verdict and reasons reach the dashboard, but gate fields show null.

**Backups.** A KT bundle for the external drive copy is at `/workspace/appsumo/backups/kt-bundle-2026-12-10.tar.gz` (box path; sha256 beside it).

## 10. Status Dec 16, 2026 (America/New_York): faster dashboard, compact cards, bulk hide

- Cards lead with what the product does: tagline, a second line from the overview, and "For: …". The big Hide button is gone; select boxes plus a bottom "Hide N" bar hide many deals in one request, and cards disappear at once.
- Newest first is the default sort (James).
- Slowness cause: every list load paged all 8,000+ `scores_v8` rows from NCB. Lists now ask for `is_latest=1` rows only, the deal view asks for one slug, and warm functions cache reads for 60 seconds.
- Bug fixed: `/api/hidden` signed hides with the tagline summary while the list used the pre-tagline one, so hidden deals with taglines came back. Both now use `signatureSummaryFor`.
- Bug fixed: the Dec 15 11:30 UTC run failed at "Upsert snapshot to NCB" (`NCB pagination for scores ran too long`). `scores` passed 15,000 rows (30 pages × 500). `MAX_PAGES` is now 100 in `pipeline/ncb_sync.py` and 60 in the dashboard reader.
- Open item: v7 `scores` grows about 1,270 rows a day (15,427 on Dec 16), so the new cap lasts about 4 weeks. Prune old v7 rows or stop writing v7 before mid-January.
- Live deploy `6b21f2a36f38b4d5b1ee121b` (PR #43, `1506a68`). Rollback: republish `6b21a084e99ace83ca464a48`.
- New NCB column `deals.overview` (TEXT, ≤500 chars, scrubbed) written by `ncb_sync.py`; added live on Dec 16. New file `dashboard/netlify/functions/_shared/product-facts-extra.json` (display only).

### CTO-114 check (Dec 16 2026, ~9:20 AM ET, Grok CTO)

- Dec 16 11:30 UTC run = `appsumo-prefilter-shadow` run `49786355703` (workflow_dispatch, started 6:30 AM ET). Step 12 **"Upsert snapshot to NCB": success**. Sync summary: run_id 49786355703, trigger dispatch, dry_run false, 1,444 ops: deals create 5 / update 22; deal_details create 5 / update 26; scores create 13 / update 1,352; price_history create 6; events create 14; runs create 1; scores_v8 0/0. The Dec 15 page-cap failure did not recur.
- NCB `deals.overview` column: present (seen in the live `deals` rows during the read-only backup inventory).
- **Open item (CTO):** v7 `scores` grows about 1,270 rows/day (16,757 rows at 9 AM ET Dec 16). `MAX_PAGES` 100 = 50,000 rows, so the cap is reached around mid-January 2027. Prune old v7 `scores` rows or stop v7 writes before then. Any prune deletes data, so it needs James's OK.

### Owned tools catalog update (Dec 16 2026, ~4:20 PM ET, Claude)

- Source of truth for owned tools is `appsumo-data:appsumo/capabilities.csv` (138 rows). `ncb_sync.py` mirrors it into NCB `owned_tools` by `name`. The sync never creates NCB columns, so a new column must be added with `ALTER TABLE` before the code that writes it ships.
- New column `owned_tools.license_status` (added live Dec 16). `codes_count` now reads the "N total" summary instead of counting `;` pieces.
- Per-tool how-to docs live in `xilb51x/command-center` under `knowledge/tools/catalog/`.

## 9. Status Dec 15, 2026 (America/New_York): dashboard card text, deal view, Ask the founder

**Problem (James).** Cards said nothing useful ("Intray is a hybrid tool."). New deals are not in the bundled `product-facts.json`, so they fell to the generic v8 fallback. The detail view showed `{{}} user(s)` template bullets and a headline glued to the next sentence, and its sections could not be closed.

**Fix, PR #37 (squash `8340782`, deploy `6b21a084e99ace83ca464a48`).**
- New NCB column `deals.tagline`. Source: the listing's `card_description` (review_new.py keeps it in seen.json), else the product page (`card_description` or story `subheader`) via asdeal.py. ncb_sync writes it; max 300 chars, emails scrubbed.
- Cards prefer the tagline. Hide signatures use the old summary, so hidden deals stay hidden.
- Deal view: every section is a `<details>`. "What it does" splits the glued headline, drops problem-statement openers and `{{}}` bullets. Sections renamed "Ways to earn with it" and "How the score was checked".
- Ask the founder: a drafted API/credits question, a Copy button and an "Ask on AppSumo" link. `pipeline/qa_watch.py` (on by default; `APPSUMO_QA_WATCH=false` turns it off) reads the 5 newest public questions on up to 60 open deals a day. Founder answers go to `deal-db/qa-watch.json` and then NCB `deal_details.qa_answers_json`.
- NCB DDL run Dec 15 (additive, nullable): `ALTER TABLE deals ADD COLUMN tagline TEXT NULL`; `ALTER TABLE deal_details ADD COLUMN qa_answers_json TEXT NULL`.
- Backfill Dec 15: `deals.tagline` set for the 148 newest live deals from the public listing API. The daily scan fills the rest.

**Open items.**
- Dec 16: the founder-answer watch is now on by default (no repo variable needed). Set `APPSUMO_QA_WATCH=false` to turn it off.
- Reviewed Dec 16: `scores_v8.secret_key` is empty in all 8,166 rows (count-only check) and no repo code writes it. It looks like an NCB platform column. Left as is; drop only with James's OK.
- `778050_appsumo_watch_1` looks unused. It was not touched; don't delete it without James.
- Flowtiq's listing `card_description` is refund boilerplate, so its card will show that text.

### v7 `scores` writes stopped (Dec 17 2026, ~9:00 AM ET, CTO Bot)

- James (Dec 16 12:01 PM ET, card t1183s4825): stop saving the old v7 scores instead of pruning. `pipeline/ncb_sync.py` constant `WRITE_V7_SCORES = False` gates the v7 `scores` block in `plan_sync`. No `scores` create/update and no v7 verdict/score change events from the daily or investigate run. Existing rows kept (18,128 rows on Dec 17). v7 scoring still feeds `deals`/`deal_details`; dashboard reads `scores_v8` only, so no deploy.
- Dec 18 2026: the daily read of `scores` is also off. See the next section. `WRITE_V7_SCORES = True` still turns both the read and the v7 writes back on.

### `scores` read dropped and `scores_v8` upserts in place (Dec 18 2026, ~10:45 AM ET)

- James approved both cuts so NoCodeBackend can archive the 18,128 legacy v7 `scores` rows and the historical `scores_v8` rows with `is_latest=0`. This repo change only stops touching those rows. It does not delete them.
- `core_tables()` omits `scores` while `WRITE_V7_SCORES` is false. `_main` calls `core_tables()` when it reads NCB, so the daily sync never pages `scores`. `scores_v8` is still read in its own phase when `APPSUMO_NCB_V8_WRITE` is exactly `true`.
- `plan_v8()` keeps one current row per slug. When that row has an NCB `id` and `score_sha` changes, the sync updates it in place (`run_id`, `scored_at`, `score_sha`, and the changed score columns; `is_latest` stays true). A slug with no current row is still a create. An unchanged `score_sha` is still a no-op, or a `v8_repairs` update when a stored text column is a strict prefix of the wanted value. A current row with no `id` still appends a new row and sets the old row's `is_latest` to false, because there is nothing to PUT. Older `is_latest` false rows are not rewritten.
- If the new `(slug, run_id)` already belongs to a different row, the update keeps the current row's `run_id`. That avoids two rows with the same natural key while the historical `is_latest=0` rows are still in the table.
- Dry-run: `apply_plan` assigns ids, finds the update by the old `(slug, run_id)` plus id, and the second plan is empty. `dashboard-ci` runs that check. `NcbClient.apply` and `apply_tolerant` PUT `/update/scores_v8/{id}`. A rejected update is retried with the same string cuts as a create (255, then 100, then 50).
- Undo: revert the commit. Restoring append-only v8 history needs the old `plan_v8` (create plus flip `is_latest`). Restoring the v7 read needs `WRITE_V7_SCORES = True`.
