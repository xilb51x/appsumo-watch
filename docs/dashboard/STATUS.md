# AppSumo Watch dashboard: status

Updated by Claude Code in each phase PR. Times are ET.

## Phases
| Phase | Branch | PR | Merged | Updated (ET) | Notes |
|---|---|---|---|---|---|
| 0 Kickoff | `dash/0-kickoff` | [#2](https://github.com/xilb51x/appsumo-watch/pull/2) | yes, `8b9de78` | 2026-11-30 2:34 PM | CTO PASS (bridge 107) |
| 1 Schema and sync dry-run | `dash/1-schema-sync` | [#3](https://github.com/xilb51x/appsumo-watch/pull/3) | yes, `702c116` | 2026-11-30 | Review: bridge 108 |
| 2 Backfill and daily write | `dash/2-backfill` | [#4](https://github.com/xilb51x/appsumo-watch/pull/4) | yes, `af7a05b` | 2026-12-01 | Writes stay off (`APPSUMO_NCB_WRITE=false`) |
| 3 Read API | `dash/3-read-api` | [#5](https://github.com/xilb51x/appsumo-watch/pull/5) | yes, `4d6453e` | 2026-12-01 | Functions `deals`, `deal`, `events`, `owned`, `runs`. No live NCB call |
| 4 Frontend | `dash/4-frontend` | [#6](https://github.com/xilb51x/appsumo-watch/pull/6) | no | 2026-11-30 9:20 PM | Static HTML, CSS, and ES modules. Watch 60+ is `watch60=1`. Investigate stays disabled. No live NCB call |
| 5 Investigate | `dash/5-investigate` | | | | |
| 6 Hardening and go-live | `dash/6-hardening` | | | | Needs `APPROVAL: Jay` first |

## Acceptance tests (spec §10)
| # | Test | Status | Evidence (run link) |
|---|---|---|---|
| 1 | Parity | not run | Live NCB compare waits until writes are turned on |
| 2 | Idempotent | offline pass (fixtures, fake NCB client, second plan empty) | `dashboard-ci` on this PR. No live NCB write |
| 3 | Change feed | offline pass | `dashboard-ci` on the Phase 1 PR |
| 4 | No secrets client-side | offline pass | Static `dashboard/public` (HTML, CSS, ES modules) and the esbuild function bundle: 0 client hits for `NCB_` or `Bearer`; server bundle has env names only. `python3 tools/scan_dashboard_bundle.py` on this PR. Gitleaks clean locally (`gitleaks detect --no-git`) |
| 5 | Egress allowlist | offline pass for the writer and the read client (https://api.nocodebackend.com only; redirects and other hosts refused) | Unit tests on this PR. Live egress waits until a deploy exists |
| 6 | No AI calls | pass for `pipeline/` and `dashboard/` | `python3 tools/check_dashboard_guardrails.py` on this PR |
| 7 | Investigate | not run | |
| 8 | Mobile (375 px) | offline pass | Headless Chrome at 375px: deals, drill-down, owned, and runs all have `scrollWidth` equal to `clientWidth` (no page-level horizontal scroll). At that width `.cards` is `display: grid` and `.data-table` is `display: none`. The drill-down shows the v7 breakdown, score history, reviews, Q&A flags, price history, and events, and Investigate is disabled. `dashboard/tests/frontend.test.mts` checks the `max-width: 640px` card CSS and 44px targets. Not a hosted-site pass |
| 9 | Access | not run | |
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
- Phase 4 (Nov 30 2026): the page is plain HTML, CSS, and ES modules with no client build and no external assets, so the strict CSP stays as it is. Filter and view state live in the query string. The Watch 60+ tab requests `GET /api/deals?watch60=1` and omits `sort` unless someone picks another order, so the API keeps score-then-deadline. `purchase_date` and `refund_by` render as unknown when null. Restricted owned fields are not read into the page. Investigate is a disabled button until Phase 5. A hidden tab or Pause refresh clears the 60-second poll. The poll calls `/api/*` and does not reload the page.

## Blockers
- Turning on NCB writes is a separate step: set repo variable `APPSUMO_NCB_WRITE` to `true` only after an explicit OK. Until then the shadow upsert step no-ops and `ncb_sync.py` / `backfill_from_branch.py` refuse to write. Parity (acceptance test 1) has not been run against NCB.
