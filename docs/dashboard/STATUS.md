# AppSumo Watch dashboard: status

Updated by Claude Code in each phase PR. Times are ET.

## Phases
| Phase | Branch | PR | Merged | Updated (ET) | Notes |
|---|---|---|---|---|---|
| 0 Kickoff | `dash/0-kickoff` | this PR | no | 2026-11-30 2:30 PM | Plan, status and the spec copy. No code |
| 1 Schema and sync dry-run | `dash/1-schema-sync` | | | | |
| 2 Backfill and daily write | `dash/2-backfill` | | | | Needs `APPROVAL: Jay` first |
| 3 Read API | `dash/3-read-api` | | | | |
| 4 Frontend | `dash/4-frontend` | | | | |
| 5 Investigate | `dash/5-investigate` | | | | |
| 6 Hardening and go-live | `dash/6-hardening` | | | | Needs `APPROVAL: Jay` first |

## Acceptance tests (spec §10)
| # | Test | Status | Evidence (run link) |
|---|---|---|---|
| 1 | Parity | not run | |
| 2 | Idempotent | not run | |
| 3 | Change feed | not run | |
| 4 | No secrets client-side | not run | |
| 5 | Egress allowlist | not run | |
| 6 | No AI calls | not run | |
| 7 | Investigate | not run | |
| 8 | Mobile (375 px) | not run | |
| 9 | Access | not run | |
| 10 | Box and PC untouched | not run | |
| 11 | Netlify credits | not run | |

## NCB parity days (needs 3 in a row)
| Date (ET) | Run | Parity |
|---|---|---|

## Blockers
- Phase 2 needs James's OK for keys and NCB writes, plus a human to create the NCB tables (bridge task, Phase 2).
