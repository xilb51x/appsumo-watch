# AppSumo Watch dashboard: status

Updated by Claude Code in each phase PR. Times are ET.

## Phases
| Phase | Branch | PR | Merged | Updated (ET) | Notes |
|---|---|---|---|---|---|
| 0 Kickoff | `dash/0-kickoff` | [#2](https://github.com/xilb51x/appsumo-watch/pull/2) | yes, `8b9de78` | 2026-11-30 2:34 PM | CTO PASS (bridge 107) |
| 1 Schema and sync dry-run | `dash/1-schema-sync` | [#3](https://github.com/xilb51x/appsumo-watch/pull/3) | yes, `702c116` | 2026-11-30 | Review: bridge 108 |
| 2 Backfill and daily write | `dash/2-backfill` | [#4](https://github.com/xilb51x/appsumo-watch/pull/4) | no | 2026-12-01 | Writes stay off (`APPSUMO_NCB_WRITE=false`) |
| 3 Read API | `dash/3-read-api` | | | | |
| 4 Frontend | `dash/4-frontend` | | | | |
| 5 Investigate | `dash/5-investigate` | | | | |
| 6 Hardening and go-live | `dash/6-hardening` | | | | Needs `APPROVAL: Jay` first |

## Acceptance tests (spec §10)
| # | Test | Status | Evidence (run link) |
|---|---|---|---|
| 1 | Parity | not run | Live NCB compare waits until writes are turned on |
| 2 | Idempotent | offline pass (fixtures, fake NCB client, second plan empty) | `dashboard-ci` on this PR. No live NCB write |
| 3 | Change feed | offline pass | `dashboard-ci` on the Phase 1 PR |
| 4 | No secrets client-side | not run | Writer prints no key; bundle scan is Phase 4 |
| 5 | Egress allowlist | offline pass for the writer (https://api.nocodebackend.com only; redirects and other hosts refused) | Unit tests on this PR. Live egress waits until writes are on |
| 6 | No AI calls | pass for `pipeline/` (CI guardrail step; `dashboard/` added when it exists) | `dashboard-ci` on the Phase 1 PR |
| 7 | Investigate | not run | |
| 8 | Mobile (375 px) | not run | |
| 9 | Access | not run | |
| 10 | Box and PC untouched | pass for Phase 1 files (CI guardrail step) | `dashboard-ci` on the Phase 1 PR |
| 11 | Netlify credits | not run | |

## NCB parity days (needs 3 in a row)
| Date (ET) | Run | Parity |
|---|---|---|

## Decisions (CTO, bridge task 107, Nov 30 2026)
- James approved the build at 2:27 PM ET. Phase 2 keys and NCB writes still need their own `APPROVAL: Jay`.
- Parity compares only `scores` rows from scheduled runs (plus the one-off backfill); Investigate rows are excluded. The run column in NCB is `run_trigger` (`schedule`, `dispatch`, `investigate`, `backfill`).
- `owned_tools`: spec columns plus `codes_count` only.
- NCB read-only key: unknown. If none exists, it's flagged as a risk in the Phase 3 PR.
- `docs/dashboard/` is the canonical spec copy. `docs/dashboard-handoff/` stays as the Nov 30 snapshot.
- Phase 2 (Dec 1 2026): the NCB tables exist. `runs.trigger` was rejected as a MySQL reserved word and created as `run_trigger`. `name` and `source` were not renamed. `APPSUMO_NCB_WRITE` stays `false`. This PR does not call NCB.

## Blockers
- Turning on NCB writes is a separate step: set repo variable `APPSUMO_NCB_WRITE` to `true` only after an explicit OK. Until then the shadow upsert step no-ops and `ncb_sync.py` / `backfill_from_branch.py` refuse to write. Parity (acceptance test 1) has not been run against NCB.
