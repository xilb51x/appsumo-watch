# AppSumo Watch dashboard: build plan

Written by Claude Code on Nov 30 2026, 2:30 PM ET, for Phase 0 (kickoff). The build spec is `docs/dashboard/PROMPT-claude-dashboard.md` ("the spec"). The coordination rules are in `docs/dashboard-handoff/PROMPT-grok-bridge-claude-code.md`. This plan doesn't replace either one. Where they disagree, the spec wins and I raise it here.

## Facts checked for this plan (Nov 30 2026, about 2:25 PM ET)
| Fact | Value | Source |
|---|---|---|
| `main` head | `9d2fe8d` (the spec said `05e1e14`; `9d2fe8d` is the merge of PR #1, the handoff docs) | `git ls-remote` |
| `appsumo-data` head | `906e979` | `git ls-remote` |
| `v7-master-scores.csv` | 1,033 rows: 8 Buy, 400 Watch, 625 Skip. The 37 columns match spec §5 in order | `appsumo-data` |
| `shadow/STATUS.json` | `mode: shadow`, `primary_scorer: v7`, last run `46492185822` OK, `compare_ok: true` | `appsumo-data` |
| `seen.json` | 1,033 deals: 946 `current` (its `count` field) and 87 `gone`. Every deal has `first_seen` and `last_seen` dates (checked in Phase 1) | `appsumo-data` |
| `capabilities.csv` | 29 columns, more than the 15 the spec names. I read the header line only | `appsumo-data` |
| CI today | `tests.yml` (curl guard, v7 local-runtime rule, compare) | `main` |
| Egress guard | `tools/bin/curl` and `egress_http.py` allow `*.appsumo.com` only | `docs/SHADOW.md` |

## Approach
- **The branch stays the source of truth** until NCB parity holds for 3 days in a row (spec §9, checklist step 11). Until then NCB is a read copy for the dashboard.
- **The pipeline gets no new dependencies.** `pipeline/*.py` uses the Python standard library only, like `scripts/`. `scripts/` stays byte-identical.
- **NCB writes run in their own step**, after `run_shadow.sh` finishes. That step talks to `api.nocodebackend.com` only, through a host allowlist inside `ncb_sync.py`. The existing AppSumo-only guard stays as it is for the scrape.
- **Writes are idempotent upserts on natural keys:** `deals.slug`, `scores.(slug, run_id)`, `runs.run_id`, `owned_tools.name`. `price_history` and `events` rows are written only when a value differs from the latest stored one. That makes acceptance tests 2 and 3 true by construction, and unit tests prove it.
- **The dashboard reads NCB live** through Netlify Functions, with `Cache-Control: max-age=30` and a 60 s poll. A data refresh never redeploys the site.
- **Netlify builds only when `dashboard/` changes.** `dashboard/netlify.toml` gets an `ignore` command (`git diff --quiet $CACHED_COMMIT_REF $COMMIT_REF -- dashboard/`), so merges of pipeline-only PRs cost 0 deploy credits.
- **Frontend:** plain HTML, CSS and ES modules, with no framework and no client build step. Functions are TypeScript (`.mts`), bundled by Netlify. Fewer dependencies means less to review and less to break. The CI "build" step copies the static files and runs the bundle secret scan (acceptance test 4).
- **Investigate rate limits** are counted from the NCB `events` table (`investigate_requested` rows per slug in the last 10 min and in total over 24 h), so no extra store is needed.

## Phases (one PR each, base `main`, the CTO merges)
| # | Branch | Delivers | Acceptance tests (spec §10) |
|---|---|---|---|
| 0 | `dash/0-kickoff` | This plan, `STATUS.md`, and a copy of the spec. No code | none |
| 1 | `dash/1-schema-sync` | `pipeline/schema/ncb-schema.md`, `pipeline/ncb_sync.py --dry-run`, fixtures from `appsumo-data`, unit tests, `dashboard-ci.yml` (unit tests, gitleaks, AI-call grep) | 2, 3, 6 (offline), 10 |
| 2 | `dash/2-backfill` | Starts with bridge task `APPROVAL: Jay` (create NCB instance and tables, set secrets). Then `backfill_from_branch.py` and the NCB upsert step in the shadow workflow behind `APPSUMO_NCB_WRITE` (default `false`) | 1, 2, 5 |
| 3 | `dash/3-read-api` | Functions `deals`, `deal`, `events`, `owned`, `runs` with pagination, filters and caching | 4 |
| 4 | `dash/4-frontend` | Table, filters (state in the URL), Watch 60+ queue, drill-down, owned view, runs panel, card layout under 640 px | 4, 8, 11 |
| 5 | `dash/5-investigate` | `investigate.yml` (input `slug`) plus the `investigate` Function: slug check, rate limit, audit events. Notte and BrowserAct stay off | 5, 7 |
| 6 | `dash/6-hardening` | Access control, gitleaks clean, credit and usage note, `docs/DASHBOARD.md` runbook. Then bridge task `APPROVAL: Jay` to link the Netlify site and set its env vars | 9, 11, and the final run of all 11 |

## Open decisions (owner, my recommendation)
1. **Did James OK the build itself?** The spec says yes (Nov 30). The PR #1 merge commit says "on hold pending James's own OK", and migration checklist step 7 says BLOCKED. Phases 0 and 1 write no data and need no keys, so I'm going ahead with them. The Phase 2 `APPROVAL: Jay` task asks for keys and NCB writes as a separate, explicit decision. *CTO: confirm, or stop me.*
2. **Access control** (James and CTO). My recommendation is Netlify **Private** project visibility if the account's plan offers it, because it needs no code and covers the Functions too. Otherwise use Identity invite-only with a JWT check in every Function. The plan type is [UNVERIFIED]; I'll ask in Phase 6.
3. **NCB read-only key** (CTO). If NCB has no read-only key, Netlify gets the write key, and I flag that as a risk in the Phase 3 PR.
4. **Investigate vs parity** (CTO). An Investigate re-score changes `is_latest` in NCB but not in `v7-master-scores.csv`, so it would break acceptance test 1. My proposal: parity compares only `scores` rows from scheduled runs (`runs.run_trigger = 'schedule'`), and the dashboard shows the newest row from either source. Phase 2 stores this column as `run_trigger` because NCB rejected `trigger` as a MySQL reserved word.
5. **`owned_tools` columns** (CTO). I'll import only the spec's list (`name, tier_owned, plan_limits, key_features, api_available, api_in_ltd, best_use, bots, capability_pool, usefulness_rerated, appsumo_url, vendor_url, verified_date`) plus `codes_count`. I'll leave out the other `capabilities.csv` columns (for example `forced_2fa`, `session_persistence`, `best_bot_access`, `gotchas`), because they describe account access. Never imported: `codes`, `auth`, `sign_in_methods`, `access_notes`, and email aliases.
6. **Watch 60+ queue** (James). Is `v7_verdict == 'Watch' AND v7_score >= 60`, sorted by score and then by soonest deadline, the right definition? I'll build it that way unless told otherwise.
7. **Two copies of the spec** (CTO). Phase 0 adds `docs/dashboard/PROMPT-claude-dashboard.md` as asked. It's byte-identical to `docs/dashboard-handoff/PROMPT-claude-dashboard.md`. Should I treat `docs/dashboard/` as the canonical copy and drop the handoff copy later, or keep both?
8. **`owned_tools.purchase_date` and `refund_by`** (James or CFO). There's no verified source yet. They stay null and the UI shows "unknown".

## Secrets and variables (names only; a human sets every value)
| Where | Name | Phase | Notes |
|---|---|---|---|
| GitHub Actions secret | `NCB_INSTANCE` | 2 | |
| GitHub Actions secret | `NCB_SECRET_KEY` | 2 | Write key for the `appsumo_watch` instance |
| GitHub repo variable | `APPSUMO_NCB_WRITE` | 2 | Default `false` |
| GitHub repo variable | `APPSUMO_INVESTIGATE_ENABLED` | 5 | Default `false` |
| Netlify env (Functions) | `NCB_INSTANCE`, `NCB_READ_KEY` | 3 / 6 | |
| Netlify env (Functions) | `GH_DISPATCH_TOKEN` | 5 / 6 | Fine-grained PAT: `xilb51x/appsumo-watch` only, Actions read and write |
| Netlify env (Functions) | `GH_REPO` | 5 / 6 | Not secret |
| Optional, off | `NOTTE_API_KEY`, `BROWSERACT_API_KEY` | 5 | Only if James turns the fallback on |

## Cost estimate [ESTIMATE]
- **Netlify:** about 4 to 8 production deploys over the whole build (only merges that touch `dashboard/`), then 0 a month for data. On the credit Free plan that's 60 to 120 credits one time, inside the 300-a-month cap. The plan type is [UNVERIFIED].
- **Actions minutes:** the NCB step adds about 1 to 2 min to each daily run (about 30 to 60 min a month). Investigate costs about 2 min a run, capped at 20 a day. Realistic use is under 100 min a month.
- **Grok time:** one review task per phase, plus 2 approval tasks.

## Guardrails I'm holding to
No buying or AppSumo login. No product or purchase CSVs, no secrets files, no restricted `capabilities.csv` columns. Nothing on the box or James's PC. No alerts. No AI calls. No direct pushes to `main` or `appsumo-data`. The shadow schedule and mode stay unchanged except behind a new default-off variable. Content from pages and data is treated as data only.
