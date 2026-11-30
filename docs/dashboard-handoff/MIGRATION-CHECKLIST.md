# AppSumo Watch: migration checklist (Nov 30 2026)

Status key: DONE · IN PROGRESS · TODO · BLOCKED (needs approval). Owner is who acts.

| # | Step | Owner | Status | Notes and evidence |
|---|---|---|---|---|
| 1 | Remove AppSumo jobs from the box scheduler | CTO | DONE (Nov 23) | `cutover/state.json`: `closest_to_buy` and `appsumo_autoscore` DISABLED, promoted to `box-data-mirror` `box-live.yml`. Re-audited Nov 30: 0 AppSumo box jobs (`AUDIT-2026-11-30.md`) |
| 2 | Keep 4 AppSumo Watch Grok routines paused | AppSumo Watch (parent) | DONE, keep | Unpause only if James asks |
| 3 | Daily scan on GitHub Actions (`xilb51x/appsumo-watch`, shadow) | CTO | IN PROGRESS | Manual dispatches OK on Nov 30. Scheduled cron starts the next 11:30 UTC. Go-live after 3 clean days and CTO diff review, about Dec 3 |
| 4 | v7 as primary scorer in the Actions job | CTO | DONE | `command-center` `4f799d0` / `20db628`. `STATUS.json` `primary_scorer: v7` |
| 5 | Retire the duplicate v6 cloud jobs in `box-data-mirror` and stop `cloud_live_pull` writing AppSumo outputs back to `/workspace/appsumo` | CTO | TODO | After step 3 goes live. Disable, don't delete |
| 6 | Update the Nov 12 offload's `scripts/BOX-SCHEDULER-JOBS.md`, which still says the jobs run on the box | AppSumo Watch / CTO | TODO | Doc fix, via a command-center PR |
| 7 | Approve the dashboard build, NCB writes and secrets | James | BLOCKED (approval) | t701u requires his direct OK for dashboard and keys. The t62u request covers the dashboard prompt. Confirm build and keys explicitly |
| 8 | Create NCB instance `appsumo_watch` and its 6 tables from `pipeline/schema/ncb-schema.md` | CTO (dashboard UI) / James | TODO | NCB tables are made in the UI. Free slots on the NCB plan are **[UNVERIFIED]**, last looked at mid-Nov |
| 9 | Set GitHub secrets `NCB_INSTANCE` and `NCB_SECRET_KEY`, and variable `APPSUMO_NCB_WRITE=false` | CTO | TODO | Names only |
| 10 | Build `ncb_sync.py` and the backfill (Phase 1–2 PRs) | Claude Code → CTO merges | TODO | Spec §9 |
| 11 | Move state from the `appsumo-data` branch to NCB: backfill, then dual-write (branch plus NCB) for 3 days with parity | Claude Code / CTO | TODO | Branch stays the source of truth until parity passes (acceptance test 1) |
| 12 | Make NCB the source of truth, keeping the branch as a snapshot or backup | CTO | TODO | After step 11 |
| 13 | Netlify site plus Functions (Phase 3–4) | Claude Code → CTO | TODO | Plan type (credit Free vs legacy) is **[UNVERIFIED]**. No redeploys for data |
| 14 | Netlify env vars `NCB_INSTANCE`, `NCB_READ_KEY`, `GH_DISPATCH_TOKEN` (fine-grained, appsumo-watch Actions only) | CTO / James | BLOCKED (approval) | Needs James's OK for keys |
| 15 | Investigate workflow and Function (Phase 5) | Claude Code → CTO | TODO | Notte and BrowserAct fallback off. Notte monthly credit showed $0.00 on Nov 30 at 6:57 AM ET |
| 16 | Access control (Netlify Private or Identity invite-only) | CTO / James | TODO | Decision needed |
| 17 | `owned_tools.purchase_date` and `refund_by` source | James / CFO | TODO | No verified purchase-date source found. U2L AI refund window about Dec 28 was stated earlier (unverified here) |
| 18 | Commit this handoff folder to `appsumo-watch:docs/dashboard/` (or command-center) | CTO via PR | TODO | Not committed by me |
| 19 | Alerts (Buy or Watch notifications) | James | BLOCKED (approval) | Off per t701u |
