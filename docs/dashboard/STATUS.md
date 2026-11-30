# AppSumo Watch dashboard: status

Updated by Claude Code in each phase PR. Times are ET.

## Phases
| Phase | Branch | PR | Merged | Updated (ET) | Notes |
|---|---|---|---|---|---|
| 0 Kickoff | `dash/0-kickoff` | [#2](https://github.com/xilb51x/appsumo-watch/pull/2) | yes, `8b9de78` | 2026-11-30 2:34 PM | CTO PASS (bridge 107) |
| 1 Schema and sync dry-run | `dash/1-schema-sync` | this PR | no | 2026-11-30 | Review: bridge 108 |
| 2 Backfill and daily write | `dash/2-backfill` | | | | Needs `APPROVAL: Jay` first |
| 3 Read API | `dash/3-read-api` | | | | |
| 4 Frontend | `dash/4-frontend` | | | | |
| 5 Investigate | `dash/5-investigate` | | | | |
| 6 Hardening and go-live | `dash/6-hardening` | | | | Needs `APPROVAL: Jay` first |

## Acceptance tests (spec §10)
| # | Test | Status | Evidence (run link) |
|---|---|---|---|
| 1 | Parity | not run | |
| 2 | Idempotent | offline pass (fixtures and the full Nov 30 snapshot); NCB run in Phase 2 | `dashboard-ci` on the Phase 1 PR |
| 3 | Change feed | offline pass | `dashboard-ci` on the Phase 1 PR |
| 4 | No secrets client-side | not run | |
| 5 | Egress allowlist | not run | |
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
- Parity compares only `scores` rows from scheduled runs (plus the one-off backfill); Investigate rows are excluded.
- `owned_tools`: spec columns plus `codes_count` only.
- NCB read-only key: unknown. If none exists, it's flagged as a risk in the Phase 3 PR.
- `docs/dashboard/` is the canonical spec copy. `docs/dashboard-handoff/` stays as the Nov 30 snapshot.

## Blockers
- Phase 2 needs James's OK for keys and NCB writes, plus a human to create the NCB tables (bridge task, Phase 2).
