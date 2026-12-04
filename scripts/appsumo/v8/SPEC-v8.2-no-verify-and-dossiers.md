# v8.2 addendum (Dec 3 2026): no `Verify` verdict, automated verification, per-tool dossiers

James, Dec 3 2026: t92u "there should never be a verify tag at all thats your job?", t93u "thats our autoations job too", t94u "our tools should build a
document off the appsumo page and the tools website and deep dive every aspect of the tool ... to get the information for you to ingest and use
intelligence to score properly". `scoring_version` stays `"v8.2"`. No CSV, NCB or API column is added, removed or renamed.

## 1. Verdicts
The only v8 verdicts are **Buy, Test, Watch, Owned, Skip**. `score_v8_2.py` asserts this for every row; `test_v8_2.NoVerify` fails the build if the
string `v = 'Verify'` (or a `Verify` sort key) comes back.

## 2. Automated verification (`verify_deal.py`, deterministic, 0 LLM tokens)
Runs inside `score_v8_2.score()` for every regex-tagged row that scores Buy or Test (hand-tagged rows are already `verified`). Inputs are the
structured AppSumo deal JSON, the v8.2 API lens, the credit-model parser, the review record and the owned-stack gap:

| Check | Pass | Soft fail (max Test) | Hard fail |
|---|---|---|---|
| deal live on the run date | yes | - | ended -> **Skip** |
| primary function | stated on the AppSumo card + >=2 body hits | only in the overview headline | not what the vendor says it is -> Watch |
| product type | software | - | templates/ebook/guide download -> Watch |
| API lens | verified on AppSumo tier table/override/docs | LTD access not stated; seen only in vendor page text; conflict | pending -> Watch |
| buyer proof | Proven | Unproven / Thin; >=10% 1-2 star reviews (n>=20) | rating < 4.0 on >=10 reviews -> Watch |
| credits | monthly refill / unlimited / feature license | BYOK, unclear capacity, monthly+one-time | one-time or expiring pool -> Watch |
| owned stack | GAP > 2 | - | owned tools cover it -> Watch |
| runtime | cloud / hybrid | local_only / browser_extension (label only, never Skip) | - |

All pass -> verdict kept (an automated Buy is possible); soft fails only -> Test; any hard fail -> Watch (Skip if ended). `tag_source` becomes
`auto_verified` when the function check passes (else stays `regex`); the -3 regex discount still applies to the score. `why` gets one
`AUTO-VERIFY pass|soft-fail|hard-fail -> X: reasons` entry, so the Detail drawer shows the reason.

Hand audit (`overrides_v8.OVR`, keys `verdict`, `audited`, `audit_note`): the audited verdict is final (an ended deal is still Skip).

Score band: when verification (automated or hand) downgrades a row, its score is capped to the band of the final verdict (Watch <= 69.9, Skip <= 49.9)
and `why` records the uncapped score, so 80+ only ever shows Buy-grade (or Owned) tools. On the Nov 30 catalog: 80+ = 4 (More Good Reviews 85.3 Buy,
Rival Ads 83.3 Buy, WPAutoBlog 81.2 Buy, MarkupGo 88.9 Owned); 6 already-Skip rows outside the 46 (5 ended deals + tough-tongue-ai) only lost score.
Dec 3 2026 audit of the 46 former Verify deals (45 local + `quotebeacon` from the live Dec 3 run; `salesblink` ended Nov 30):
Buy 1 (More Good Reviews), Test 1 (Sticker Mule Pro), Watch 30, Skip 14. Two template/ebook downloads got `no_api` API overrides.

## 3. Dossiers (`build_dossier.py`)
`python3 scripts/appsumo/v8/build_dossier.py --slugs a,b | --from-csv catalog.csv --verdict Buy,Test,Watch [--fallback-cmd "<notte|brightdata> {url}"]`
writes `$APPSUMO_DOSSIER_DIR/<slug>.json` + `.md` (default `/workspace/appsumo/v8/dossiers`). Sections: what it is/does (vendor card, headline, TL;DR,
capabilities, best-for, alternative-to, integrations), every tier with each limit classed recurring/one-time/expiring/delayed-unlock/unlimited/capacity,
API/MCP/webhooks (scorer lens + a fresh `verify_api.verify()` crawl, exact source URL, pages checked, Zapier/Make/n8n/webhook mentions), runtime and
rights (white-label/custom-domain/client/agency/resale by tier, refund/redeem/stacking/end date), vendor health (reviews, star distribution, AppSumo review
summary, praise, complaints, founder Q&A, red-flag terms, founded/size/HQ, RDAP domain age, lowest $/mo seen on vendor pages vs the LTD entry) and fit
(owned overlap, income streams, RTM fit, v8.2 score/verdict/why). Cache = deal fingerprint + 30-day TTL (`--force` rebuilds). Emails are redacted.
`--fallback-cmd` is called only when plain HTTP is blocked/JS-only; it must print the page HTML to stdout.

### Proposed workflow wiring (CTO)
`github-actions-build-dossier.yml` (proposal, not active) runs daily after `verify-api.yml`: builds dossiers for new/changed Buy/Test/Watch rows
(fingerprint/TTL aware), commits them to the `appsumo-data` branch under `dossiers/`, and uses the same egress allowlist as `verify-api.yml`
plus `rdap.org`. Notte/Bright Data fallback: set repo secret `NOTTE_API_KEY` (or `BRIGHTDATA_API_TOKEN`) and pass
`--fallback-cmd "python3 tools/fetch_fallback.py {url}"` (a 20-line wrapper the CTO owns; secret values never in the repo or logs).
Dashboard use: `tools/build_product_facts.py` can read `dossiers/*.json` `what_it_is` + `tiers` + `proof` for the Detail "What it does" section.

## 4. Dashboard changes the CTO needs (not in this patch; show James phone + desktop screenshots before deploy)
1. `dashboard/public/urlstate.js:18` `V8_VERDICTS` -> `["Buy", "Test", "Watch", "Owned", "Skip"]` (an old `?v8_verdict=Verify` bookmark is then ignored).
2. `dashboard/netlify/functions/_shared/shape.mts:37` same list (then `/api/deals?v8_verdict=Verify` returns 400, like `api_status=unknown`; the sort index in `deals.mts:78` follows the list).
3. `dashboard/public/render.js:61` drop `Verify: "?"` from `VERDICT_GLYPH`.
4. `dashboard/public/styles.css`: delete `--verify-ink`, `--verify-bg` (l.16), `--rail-verify` (l.22), `.rail-verify` (l.155), `.v-verify` (l.200).
5. Tests: `dashboard/tests/frontend.test.mts:630` chips -> `["All", "Buy", "Test", "Watch", "Owned", "Skip"]`; `dashboard/tests/read-api.test.mts:384` fixture `v8_verdict: "Verify"` -> `"Test"` (or `"Watch"`) and the facet expectations at l.410 and l.489 drop `Verify`; add one test that `?v8_verdict=Verify` is 400 and that no rendered page contains the text `Verify`.
6. Mobile verdict chip row: 6 pills (All + 5) instead of 7 -> re-check the two-row layout at 390px and 375px (no clipping) and re-shoot screenshots.
7. `pipeline/schema/ncb-scores-v8-PROPOSED.md:12` doc enum -> `Buy / Test / Watch / Owned / Skip` (NCB column `v8_verdict` VARCHAR(10) unchanged).
8. Detail drawer: show the `AUTO-VERIFY ...` / `hand-audit ...` `why` entry under the verdict as "How this verdict was checked".
