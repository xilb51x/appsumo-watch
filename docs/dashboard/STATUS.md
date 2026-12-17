# AppSumo Watch dashboard: status

Updated by Claude Code in each phase PR. Times are ET.

## Phases
| Phase | Branch | PR | Merged | Updated (ET) | Notes |
|---|---|---|---|---|---|
| 0 Kickoff | `dash/0-kickoff` | [#2](https://github.com/xilb51x/appsumo-watch/pull/2) | yes, `8b9de78` | 2026-11-30 2:34 PM | CTO PASS (bridge 107) |
| 1 Schema and sync dry-run | `dash/1-schema-sync` | [#3](https://github.com/xilb51x/appsumo-watch/pull/3) | yes, `702c116` | 2026-11-30 | Review: bridge 108 |
| 2 Backfill and daily write | `dash/2-backfill` | [#4](https://github.com/xilb51x/appsumo-watch/pull/4) | yes, `af7a05b` | 2026-12-01 | Writes stay off (`APPSUMO_NCB_WRITE=false`) |
| 3 Read API | `dash/3-read-api` | [#5](https://github.com/xilb51x/appsumo-watch/pull/5) | yes, `4d6453e` | 2026-12-01 | Functions `deals`, `deal`, `events`, `owned`, `runs`. No live NCB call |
| 4 Frontend | `dash/4-frontend` | [#6](https://github.com/xilb51x/appsumo-watch/pull/6) | yes, `87e8c27` | 2026-11-30 9:20 PM | Static HTML, CSS, and ES modules. Watch 60+ is `watch60=1`. Investigate stays disabled. No live NCB call |
| 5 Investigate | `dash/5-investigate` | [#7](https://github.com/xilb51x/appsumo-watch/pull/7) | yes, `159adeb` | 2026-12-01 | `investigate.yml` plus `POST /api/investigate`. Both flags stay off. No live NCB or GitHub dispatch |
| 6 Hardening and go-live | `dash/6-hardening` | [#8](https://github.com/xilb51x/appsumo-watch/pull/8) | no | 2026-11-30 9:45 PM | Code complete: passcode gate and `docs/DASHBOARD.md`. Ready for one Netlify production deploy after merge and `APPROVAL: Jay` for site link and env vars. This PR does not deploy |

## Acceptance tests (spec §10)
| # | Test | Status | Evidence (run link) |
|---|---|---|---|
| 1 | Parity | not run | Live NCB compare waits until writes are turned on |
| 2 | Idempotent | offline pass (fixtures, fake NCB client, second plan empty) | `dashboard-ci` on this PR. No live NCB write |
| 3 | Change feed | offline pass | `dashboard-ci` on the Phase 1 PR |
| 4 | No secrets client-side | offline pass | Static `dashboard/public` (HTML, CSS, ES modules) and the esbuild function bundle: 0 client hits for `NCB_` or `Bearer`; server bundle has env names only. `python3 tools/scan_dashboard_bundle.py` on this PR. Gitleaks clean locally (`gitleaks detect --no-git`) |
| 5 | Egress allowlist | offline pass for the writer, the read client, and Investigate (https://api.nocodebackend.com and, for dispatch only, https://api.github.com; redirects and other hosts refused). The workflow fetch uses the existing AppSumo curl allowlist | Unit tests on this PR. Live egress waits until a run with `APPSUMO_INVESTIGATE_ENABLED=true` |
| 6 | No AI calls | pass for `pipeline/` and `dashboard/` | `python3 tools/check_dashboard_guardrails.py` on this PR |
| 7 | Investigate | offline pass | Bad slug returns 400. The 21st `investigate_requested` in 24 hours and a second request for the same slug inside 10 minutes return 429. A known slug writes `investigate_requested` and the dispatch body is `{ref: main, inputs: {slug}}`. `ncb_sync.py --trigger investigate --only-slug` writes `investigate_done` for that slug only. Live dispatch was not run (`APPSUMO_INVESTIGATE_ENABLED` and `APPSUMO_NCB_WRITE` stay off) |
| 8 | Mobile (375 px) | offline pass | Headless Chrome at 375px: deals, drill-down, owned, and runs all have `scrollWidth` equal to `clientWidth` (no page-level horizontal scroll). At that width `.cards` is `display: grid` and `.data-table` is `display: none`. The drill-down shows the v7 breakdown, score history, reviews, Q&A flags, price history, and events, and Investigate is disabled. `dashboard/tests/frontend.test.mts` checks the `max-width: 640px` card CSS and 44px targets. Not a hosted-site pass |
| 9 | Access | offline pass | With `DASHBOARD_PASSCODE` set, `GET /api/deals` and the other `/api/*` handlers return 401 without a valid HMAC cookie. A wrong passcode is 401 and does not set a cookie. The right passcode sets `aw_session` as `HttpOnly; Secure; SameSite=Strict`. A tampered or expired cookie is 401. `DELETE /api/auth` clears the cookie. An unset passcode is 503 `dashboard passcode not configured` unless `DASHBOARD_ALLOW_ANON=true`. The passcode is not in the response or console output. `dashboard/tests/auth.test.mts` on this PR. Not a hosted-site pass |
| 10 | Box and PC untouched | pass for `pipeline/`, `dashboard/` and the dashboard workflow | `python3 tools/check_dashboard_guardrails.py` on this PR |
| 11 | Netlify credits | offline pass for the ignore rule | `dashboard/netlify.toml` ignore exits 0 when `dashboard/` is unchanged, so a pipeline-only merge skips the deploy. No production deploy was run |

## NCB parity days (needs 3 in a row)
| Date (ET) | Run | Parity |
|---|---|---|

## Decisions (CTO, bridge task 107, Nov 30 2026)
- James approved the build at 2:27 PM ET. Phase 2 keys and NCB writes still need their own `APPROVAL: Jay`.
- Parity compares only `scores` rows from scheduled runs (plus the one-off backfill); Investigate rows are excluded. The run column in NCB is `run_trigger` (`schedule`, `dispatch`, `investigate`, `backfill`).
- `owned_tools`: spec columns plus `codes_count` only.
- NCB read-only key: still unknown. This phase does not call NCB, so it does not prove whether a separate read-only key exists. **Risk:** the Functions read `NCB_READ_KEY` and use `NCB_SECRET_KEY` only when `NCB_READ_KEY` is unset. If NCB has no read-only key, a deploy that sets the write key under either name gives the Functions write access. Prefer a read-only key in `NCB_READ_KEY` and leave `NCB_SECRET_KEY` unset on Netlify.
- `docs/dashboard/` is the canonical spec copy. `docs/dashboard-handoff/` stays as the Nov 30 snapshot.
- Phase 2 (Dec 1 2026): the NCB tables exist. `runs.trigger` was rejected as a MySQL reserved word and created as `run_trigger`. `name` and `source` were not renamed. `APPSUMO_NCB_WRITE` stays `false`. Phase 2 does not call NCB.
- Phase 3 (Dec 1 2026): the read API uses `run_trigger` and the `owned_tools` allowlist. It does not call NCB. `Cache-Control: max-age=30` is set on successful reads. The Watch 60+ queue is `v7_verdict == Watch` and `v7_score >= 60`, sorted by score then soonest `deadline_iso`.
- Phase 4 (Nov 30 2026): the page is plain HTML, CSS, and ES modules with no client build and no external assets, so the strict CSP stays as it is. Filter and view state live in the query string. The Watch 60+ tab requests `GET /api/deals?watch60=1` and omits `sort` unless someone picks another order, so the API keeps score-then-deadline. `purchase_date` and `refund_by` render as unknown when null. Restricted owned fields are not read into the page. A hidden tab or Pause refresh clears the 60-second poll. The poll calls `/api/*` and does not reload the page.
- Phase 5 (Dec 1 2026): Investigate is `POST /api/investigate`. The slug must match `^[a-z0-9-]{1,80}$` and must already be in `deals`. Rate limits are counted from `events` rows with kind `investigate_requested`: 1 per slug per 10 minutes, and 20 total per 24 hours. The function writes that audit row, then dispatches `.github/workflows/investigate.yml` with the slug in the env, not inside a shell expression. The workflow no-ops unless `APPSUMO_INVESTIGATE_ENABLED` is exactly `true`. It re-fetches one public product page through the AppSumo curl allowlist, re-scores with `tools/run_v7.py`, and upserts with `run_trigger=investigate` only when `APPSUMO_NCB_WRITE` is exactly `true`. It does not push to `main` or `appsumo-data`. The drill-down button shows pending, success, cooldown, and error with `textContent` only. This phase does not call NCB, GitHub, Notte, or BrowserAct, and it does not turn either flag on.
- Phase 6 (Nov 30 2026): Netlify Personal/Free has no Private project visibility, so every Function checks `DASHBOARD_PASSCODE` from the environment. Unset fails closed with 503 unless `DASHBOARD_ALLOW_ANON` is exactly `true` (tests and local only). A matching passcode sets an HMAC-signed `HttpOnly; Secure; SameSite=Strict` cookie for 12 hours. `GET /api/auth` reports `{authenticated: true/false}` with `Cache-Control: no-store`. The page shows a CSP-safe sign-in overlay on 401. `docs/DASHBOARD.md` is the runbook: instance `778050_appsumo_watch`, `runs.run_trigger`, secret names, backfill, the two flags, the 3-day parity rule, the credit note, and rollback. Phases 0–6 code is complete and ready for a single production deploy after `APPROVAL: Jay` sets the Netlify env. This phase does not deploy, does not call NCB or GitHub, and does not turn either flag on.

- Dec 15 2026: PR #37 (`8340782`) is deployed (`6b21a084e99ace83ca464a48`). Cards use `deals.tagline`; deal sections are collapsible; Ask the founder plus `pipeline/qa_watch.py` (on by default since Dec 16; `APPSUMO_QA_WATCH=false` turns it off). New NCB columns: `deals.tagline`, `deal_details.qa_answers_json`.

## Blockers
- Turning on NCB writes is a separate step: set repo variable `APPSUMO_NCB_WRITE` to `true` only after an explicit OK. Until then the shadow upsert step no-ops and `ncb_sync.py` / `backfill_from_branch.py` refuse to write. Parity (acceptance test 1) has not been run against NCB.
