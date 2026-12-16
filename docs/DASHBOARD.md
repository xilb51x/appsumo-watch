# AppSumo Watch dashboard runbook

Operational notes for the Netlify dashboard, the NCB copy, and the GitHub Actions jobs that fill it. Secret **values** are never written here. A human sets every value. This file names them only.

The code for Phases 0–6 is complete. Do not deploy this site, turn on writes, or turn on Investigate until the `APPROVAL: Jay` step below is done. `appsumo-data` stays the source of truth until the parity rule in this file holds.

## Architecture

```
AppSumo public pages
        │  HTTPS GET only, existing curl allowlist (*.appsumo.com)
        ▼
GitHub Actions (xilb51x/appsumo-watch)
        │  appsumo-prefilter-shadow.yml   daily scan, shadow mode
        │  investigate.yml                one slug, workflow_dispatch
        │  both upsert only when their flag is exactly true
        ▼
NCB instance 778050_appsumo_watch
        │  read by Netlify Functions only
        ▼
Netlify site (dashboard/public + dashboard/netlify/functions)
        │  public JSON reads; Investigate stays gated
        ▼
James's browser
```

- The browser never receives `NCB_INSTANCE`, `NCB_READ_KEY`, `NCB_SECRET_KEY`, `GH_DISPATCH_TOKEN`, or `DASHBOARD_PASSCODE`. Those stay in Netlify Function env or GitHub Actions secrets.
- A data refresh does not redeploy the site. The page polls `GET /api/*` every 60 seconds.
- Functions: `deals`, `deal`, `events`, `owned`, `runs`, `investigate`, `auth`, `hidden`.
- Card text (Dec 15): `deals.tagline` (AppSumo `card_description`) first, then `product-facts.json`, then the v8 fallback. Hide signatures use the pre-tagline summary, so new taglines never un-hide a deal.
- Card layout (Dec 16): tagline, then `card_detail` (the opening of the product overview, starting where the product is named and skipping the repeated tagline), then "For: …" (`best_for`), then one facts line (API badge and score, own-use price and tier, credit warning). Overview source: `product-facts.json`, then `product-facts-extra.json` (329 deals added after the facts were frozen; display only, never used for hide signatures), then NCB `deals.overview` (filled by the daily scan).
- Hiding (Dec 16): each card has a select box; ticked cards show a bottom bar "Hide N" / "Unhide N". Cards leave the page at once and `/api/hidden` takes `{slugs:[...], action}` (up to 100) in one request. The hide signature now uses the same pre-tagline summary as the list, so a hidden deal no longer comes back on the next load.
- Speed (Dec 16): lists read only the latest `scores_v8` rows (`?is_latest=1`, about 1,400 instead of 8,000+); the deal view reads only that deal's rows (`?slug=`); a 60-second read cache in each warm function serves repeat clicks. Filtered reads fall back to a full read if NCB refuses the filter. Default sort is Newest first; Best first is `sort=v8`.
- Ask the founder (Dec 15): the deal view drafts an API/credits question for unconfirmed deals and links to `https://appsumo.com/products/<slug>/questions/`. Founder answers come from `deal_details.qa_answers_json`.
- Successful reads send `Cache-Control: max-age=30`. Auth responses send `Cache-Control: no-store`.

### NCB instance and `runs.run_trigger`

The live instance id is `778050_appsumo_watch`. Put that string in the `NCB_INSTANCE` secret (GitHub and, for reads, Netlify). It is an instance id, not the bearer key. The key stays in `NCB_SECRET_KEY` or `NCB_READ_KEY`.

NCB rejected the column name `trigger` because it is a MySQL reserved word. The column is `run_trigger`. Values written by this repo:

| `run_trigger` | Who writes it |
|---|---|
| `schedule` | Daily shadow workflow (`github.event_name` is not `workflow_dispatch`) |
| `dispatch` | Shadow workflow started with `workflow_dispatch` |
| `backfill` | `pipeline/backfill_from_branch.py` (it forces this value) |
| `investigate` | `investigate.yml` / `ncb_sync.py --trigger investigate` |

Parity ignores `investigate` rows. Compare `scores` where `is_latest` is true and the row's run has `run_trigger` of `schedule` or `backfill` with `appsumo/reports/v7-master-scores.csv` on `appsumo-data` (same slugs, same `v7_verdict`, same `v7_score`, same counts by verdict).

## Access control

James asked to remove the dashboard passcode on 2026-12-01. The site is public at the CDN. Read-only `GET` functions (`/api/deals`, `/api/deal/:slug`, `/api/events`, `/api/owned`, `/api/runs`) do not require a cookie. The browser loads the dashboard immediately. There is no sign-in overlay.

`POST /api/investigate` still uses the passcode gate. `GH_DISPATCH_TOKEN` remains unset, so Investigate stays off even if a session cookie is present. The live page does not render the Investigate button.

| Netlify env (Functions) | Required in production | Meaning |
|---|---|---|
| `DASHBOARD_PASSCODE` | keep set as defense for Investigate only | Shared passcode used by `/api/auth` and `POST /api/investigate`. Unset or empty fails those endpoints closed unless `DASHBOARD_ALLOW_ANON` is exactly `true`. Read APIs ignore it. |
| `DASHBOARD_ALLOW_ANON` | leave unset | Exactly `true` skips the remaining passcode gate only when `DASHBOARD_PASSCODE` is unset. Tests and local only. |

Behavior:

- Read `GET /api/*` endpoints return JSON without a session cookie. They never include `NCB_*`, `GH_DISPATCH_TOKEN`, or `DASHBOARD_PASSCODE` in the response.
- `POST /api/investigate` still requires a valid HMAC-SHA256 session cookie when `DASHBOARD_PASSCODE` is set. Missing or invalid returns `401` JSON `{"error":"Authentication required"}`. `DASHBOARD_ALLOW_ANON` does not bypass a configured passcode on that write endpoint.
- `DASHBOARD_PASSCODE` unset and `DASHBOARD_ALLOW_ANON` not exactly `true`: `/api/auth` and `POST /api/investigate` return `503` JSON `{"error":"dashboard passcode not configured"}`. Read APIs still return 200.
- `POST /api/auth` with JSON `{"passcode":"..."}` compares the value with `crypto.timingSafeEqual` (via a SHA-256 digest, so length is not a shortcut). A match sets cookie `aw_session`. Attributes: `HttpOnly`, `Secure`, `SameSite=Strict`, `Path=/`, `Max-Age` 12 hours. The cookie value is `v1.<exp>.<hmac>`, not the passcode.
- `GET /api/auth` returns `{"authenticated":true}` or `{"authenticated":false}` with `Cache-Control: no-store`.
- `DELETE /api/auth` clears the cookie (`Max-Age=0`, same security attributes). The signature is stateless, so a copy of the cookie made before logout still works until `exp`. Changing `DASHBOARD_PASSCODE` invalidates every cookie.
- The strict CSP, `X-Frame-Options: DENY`, and `noindex` headers in `dashboard/netlify.toml` stay as they are.

Do not log `DASHBOARD_PASSCODE`, the cookie value, or request bodies.

## Secrets and variables (names only)

Set these in GitHub → Settings → Secrets and variables → Actions, or in the Netlify site's Function env. Never put the values in git, logs, the browser bundle, or a pull request.

### GitHub Actions secrets

| Name | Used by | Notes |
|---|---|---|
| `NCB_INSTANCE` | shadow upsert, investigate upsert, backfill | Instance id `778050_appsumo_watch` |
| `NCB_SECRET_KEY` | same, write key | Passed into the job only when the matching write flag is exactly `true` |
| `NOTTE_API_KEY` | not wired | Leave unset. Notte stays off |
| `BROWSERACT_API_KEY` | not wired | Leave unset. BrowserAct stays off |

### GitHub Actions variables

| Name | Default while off | Exactly `true` means |
|---|---|---|
| `APPSUMO_PREFILTER_SHADOW` | existing | `false` disables the shadow workflow |
| `APPSUMO_NCB_WRITE` | unset / not `true` | The shadow upsert step and `investigate.yml` may write to NCB |
| `APPSUMO_INVESTIGATE_ENABLED` | unset / not `true` | `investigate.yml` fetches and re-scores one public product page |
| `APPSUMO_QA_WATCH` | on (unset); `false` turns it off | The daily run calls `pipeline/qa_watch.py` (public Q&A read, never posts) to pick up founder answers about API or credits. Optional `APPSUMO_QA_WATCH_MAX` (default 60 pages a day) |

Any other value, including empty, `false`, `True`, or `1`, is off.

### Netlify Function env

| Name | Notes |
|---|---|
| `NCB_INSTANCE` | Same instance id as the GitHub secret |
| `NCB_READ_KEY` | Prefer a read-only key. If this is unset, the Functions fall back to `NCB_SECRET_KEY`, which would give them write access. Leave `NCB_SECRET_KEY` unset on Netlify when a read-only key exists |
| `NCB_SECRET_KEY` | Fallback only. Do not set it on Netlify if `NCB_READ_KEY` is set |
| `GH_DISPATCH_TOKEN` | Fine-grained PAT for `xilb51x/appsumo-watch` only, Actions read and write, nothing else |
| `GH_REPO` | Not secret. Set to `xilb51x/appsumo-watch` |
| `DASHBOARD_PASSCODE` | Still used to gate `POST /api/investigate` and `/api/auth`. Not required for read APIs |
| `DASHBOARD_ALLOW_ANON` | Do not set this in production |

`GH_DISPATCH_TOKEN` is used only by `POST /api/investigate` to dispatch `.github/workflows/investigate.yml` with `{ref: main, inputs: {slug}}`.

## How to run the backfill

`pipeline/backfill_from_branch.py` reads a checkout of `appsumo-data`. It does not fetch git and it does not push. It always uses `run_trigger=backfill`.

Dry-run (no socket, safe anytime):

```bash
python3 pipeline/backfill_from_branch.py --data-dir /path/to/appsumo-data-checkout --dry-run
```

A second dry-run with the state file from the first prints `"ops": 0` when the snapshot is unchanged. Unit tests cover that. A real write opens `https://api.nocodebackend.com` only, and only when `APPSUMO_NCB_WRITE` is exactly `true` and both `NCB_INSTANCE` and `NCB_SECRET_KEY` are present:

```bash
APPSUMO_NCB_WRITE=true \
  python3 pipeline/backfill_from_branch.py --data-dir /path/to/appsumo-data-checkout
```

Do not set `APPSUMO_NCB_WRITE` in the shell of a shared log, and do not echo the key. If the variable is not exactly `true`, the script refuses to write. Natural keys make a second run a no-op when the snapshot is unchanged (`deals.slug`, `scores.(slug, run_id)`, `runs.run_id`, `owned_tools.name`). `price_history` and `events` gain a row only when a value changed.

## Turning writes and Investigate on or off

Both flags ship off. Leave them off until James says otherwise.

1. GitHub repo → Settings → Secrets and variables → Actions → Variables.
2. Set `APPSUMO_NCB_WRITE` to the exact string `true` to allow NCB upserts from the shadow workflow, from `investigate.yml`, and from a backfill process that sees that environment. Set it to `false` or delete it to stop writes on the next job. In-flight requests are not cancelled by the variable change.
3. Set `APPSUMO_INVESTIGATE_ENABLED` to the exact string `true` to let `investigate.yml` pass its gate. The workflow still does not push to `main` or `appsumo-data`. It re-scores one slug with `tools/run_v7.py` and upserts with `run_trigger=investigate` only when `APPSUMO_NCB_WRITE` is also exactly `true`. Set the variable to `false` or delete it to make the workflow no-op again.
4. The dashboard button can still call `POST /api/investigate` when the Netlify token is set. That only queues a GitHub run. The run no-ops while `APPSUMO_INVESTIGATE_ENABLED` is not `true`. Rate limit: 1 request per slug per 10 minutes, 20 `investigate_requested` events per 24 hours.

Notte and BrowserAct stay unwired. Do not add `NOTTE_API_KEY` or `BROWSERACT_API_KEY` to turn them on from this runbook.

## Three-day parity rule

`appsumo-data` remains the source of truth until NCB matches it for **3 days in a row**. One good day does not retire the branch.

Each day after writes are on:

1. Take the latest successful shadow run.
2. Compare NCB `scores` rows with `is_latest = true` whose run has `run_trigger` `schedule` or `backfill` to `v7-master-scores.csv` on `appsumo-data`.
3. Require the same slug set, the same `v7_verdict`, the same `v7_score`, and the same counts by verdict (Buy, Watch, Skip).
4. Record the date, the run id, and pass or fail in `docs/dashboard/STATUS.md` under "NCB parity days".

Investigate re-scores change `is_latest` in NCB and not in the CSV. They are excluded from the compare on purpose. The dashboard still shows the newest score from either source.

After 3 passing days in a row, a separate decision can stop treating the branch as the source of truth. Until that decision, do not delete `appsumo-data`, do not skip the shadow commit, and rebuild NCB from the branch if the two diverge.

## Netlify credits and Actions minutes

[ESTIMATE, from the Phase 0 plan. The account plan was unverified then. Personal/Free is why the passcode gate exists.]

- On the credit Free plan, a production deploy costs 15 credits and the monthly cap is 300. When credits run out, every project on the account pauses.
- `dashboard/netlify.toml` sets an `ignore` command. Netlify skips the build (0 deploy credits) when `dashboard/` is unchanged between `CACHED_COMMIT_REF` and `COMMIT_REF`. Pipeline-only merges do not deploy. The first build, with an empty cached ref, still runs.
- Deploys happen on merges to `main` that touch `dashboard/`. Data refreshes deploy nothing. The whole build was estimated at 4 to 8 production deploys (about 60 to 120 credits, one time).
- The NCB upsert adds about 1 to 2 minutes to the daily shadow job (about 30 to 60 minutes a month). Investigate is about 2 minutes a run, capped at 20 runs a day by the Function. Realistic use is under 100 Actions minutes a month.
- Do not redeploy to refresh deal data.

## Rollback

Pick the smallest step that stops the bad behavior.

1. **Stop NCB writes now.** Set the `APPSUMO_NCB_WRITE` variable to `false` or delete it. The next shadow run and the next investigate run skip the upsert. `ncb_sync.py` and `backfill_from_branch.py` refuse to write. The branch is unchanged by that toggle.
2. **Stop Investigate now.** Set `APPSUMO_INVESTIGATE_ENABLED` to `false` or delete it. Dispatches still return from GitHub, and the workflow exits at its gate without fetching or scoring.
3. **Close Investigate / rotate the leftover passcode.** Unset `DASHBOARD_PASSCODE` and leave `DASHBOARD_ALLOW_ANON` unset. `POST /api/investigate` and `/api/auth` return 503. Read APIs stay public. To rotate a leaked passcode, set a new `DASHBOARD_PASSCODE`. Old cookies stop working. Taking the public dashboard offline requires unpublishing the Netlify site or reverting to a passcode-gated deploy.
4. **Rebuild NCB from the branch.** With writes explicitly allowed, run `pipeline/backfill_from_branch.py` against a fresh `appsumo-data` checkout. Idempotent upserts replace rows on natural keys. Do this only when a human has allowed writes.
5. **Revert a dashboard deploy.** Revert the merge commit on `main` (a new PR; do not push to `main` by hand) or publish a previous Netlify production deploy from the Netlify UI. The ignore rule means a revert that does not touch `dashboard/` will not roll the site back. A site rollback has to be a deploy whose commit changes `dashboard/`, or a manual publish of an older deploy.
6. **Do not** force-push `appsumo-data` to undo a dashboard bug. The shadow workflow already has its own data-branch rollback if the shadow commit itself fails. NCB is a read copy until the 3-day rule passes.

## Go-live (human)

Code is ready for one production deploy. Before that deploy, a human does this. It is an `APPROVAL: Jay` decision:

1. Link the Netlify site to `xilb51x/appsumo-watch` with base directory `dashboard`.
2. Set the Netlify Function env names in the table above. Set `DASHBOARD_PASSCODE`. Do not set `DASHBOARD_ALLOW_ANON`.
3. Confirm GitHub secrets `NCB_INSTANCE` and `NCB_SECRET_KEY` exist, and that `APPSUMO_NCB_WRITE` and `APPSUMO_INVESTIGATE_ENABLED` are not `true` until a separate OK.
4. Merge this phase, which is the deploy that publishes the site. Further pipeline-only merges should cost 0 credits.

This repository does not deploy from the phase PR, does not call NCB, and does not dispatch GitHub.

## Acceptance tests (spec §10)

| # | Test | How to tell it passed |
|---|---|---|
| 1 | Parity | Not run against live NCB until writes are on. Then 3 days in a row, recorded in `docs/dashboard/STATUS.md`. Offline sync tests check the column rules. |
| 2 | Idempotent | `dashboard-ci`: second dry-run ops is 0. Unit tests: a second plan is empty. |
| 3 | Change feed | Fixture with one changed `plus_price` yields one `price_history` row and one `price_change` event. |
| 4 | No secrets client-side | `tools/scan_dashboard_bundle.py` on `dashboard/public` and the esbuild bundle (including `auth.mts`) reports 0 hits. Gitleaks `detect --no-git` is clean. |
| 5 | Egress allowlist | Writer, read client, and Investigate allow only `https://api.nocodebackend.com` and, for dispatch, `https://api.github.com`. The product fetch uses the AppSumo curl allowlist. Redirects and other hosts are refused. |
| 6 | No AI calls | `tools/check_dashboard_guardrails.py` finds 0 AI-call hits in `pipeline/` and `dashboard/`. |
| 7 | Investigate | Bad slug is 400. A second request for the same slug inside 10 minutes, and the 21st `investigate_requested` in 24 hours, are 429. A known slug writes `investigate_requested` and the dispatch body is `{ref: main, inputs: {slug}}`. Live dispatch stays off while `APPSUMO_INVESTIGATE_ENABLED` is not `true`. |
| 8 | Mobile (375 px) | Card CSS under 640 px hides the table, shows cards, and uses 44 px targets. Headless check on the static page: no page-level horizontal scroll. |
| 9 | Access | With `DASHBOARD_PASSCODE` set, `GET /api/deals` without a valid cookie is 401. A tampered cookie is 401. The right passcode sets the signed cookie. Unset passcode is 503 unless `DASHBOARD_ALLOW_ANON=true`. |
| 10 | Box and PC untouched | `tools/check_dashboard_guardrails.py` finds no cron, scheduler, systemd, launchd, or box path in `pipeline/`, `dashboard/`, or the dashboard workflows. |
| 11 | Netlify credits | `dashboard/netlify.toml` ignore exits 0 when `dashboard/` is unchanged, so a pipeline-only merge skips the deploy. No production deploy is part of the phase PR. |

Offline evidence for 2–11 is the `dashboard-ci` run on the phase PR plus the local commands in that PR body. Test 1 stays open until live parity.
