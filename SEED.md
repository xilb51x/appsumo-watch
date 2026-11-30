# appsumo-data seed

Seeded 2026-11-30 from the live box catch-up (America/New_York). Live files were read only.
Secret and email-alias scan was run before copy. `capabilities.csv` is the command-center c17d8e2 copy with proxied-mail aliases already replaced by `<proxied-alias-redacted>`. The live box `capabilities.csv` was not copied.
`scores.json` was not rewritten by the catch-up (backup `scores.json.bak-20261130` matches the live file).

## Files

| Path | source mtime (ET, box clock) | bytes | sha256 |
|---|---|---:|---|
| `appsumo/deal-db/seen.json` | 2026-11-30 12:56 PM ET | 485218 | `436dda3a2103c6871d34698750b9686eda0e199349ce738c3f235a09e8fce862` |
| `appsumo/reports/v6-master-scores.csv` | 2026-11-30 12:58 PM ET | 1110832 | `a82ad9fb75b49bac07e2c7332dc8bd123ed1e190cd272c620b740a11a127b6c0` |
| `appsumo/deal-db/backtest-2026-10-29/closest_to_buy.csv` | 2026-11-30 12:58 PM ET | 2665 | `d350e1f77a48b69cd97d3151946268e4b408c607f37519509477d94ecb8960d2` |
| `appsumo/deal-db/scores.json` | 2026-11-26 12:58 PM ET (unchanged by the Nov 30 catch-up) | 1057090 | `953f32134d9c1414c47f2e3baa8de798455ff18642d5386d3a50b1968689ce64` |
| `appsumo/deal-db/portfolio-combos-2026-10-29.csv` | 2026-11-26 1:01 PM ET | 8804 | `754c570bb1fbcf45dace148b59a16a7c58ec173d936030b642fe63ccce4b928a` |
| `appsumo/reports/rescore-v6-522-2026-10-30.csv` | 2026-11-30 7:34 AM ET (present on box) | 430397 | `1f5d7bafa11a1659f03a37b07820424970aae97e10d78eed8d89123cd83e0329` |
| `appsumo/capabilities.csv` | command-center c17d8e2 redacted copy | 117003 | `6924f5e83b6bd24799720aa2feb0dce4e2fa4210bed2000395b5f781099fda42` |
| `baseline/2026-11-30/SUMMARY.md` | 2026-11-30 12:59 PM ET | 13459 | `4899d458577c4a77807ed832cf261e891aacdaf783f93f4d8fcd822d37999e65` |
| `baseline/2026-11-30/INDEX.md` | 2026-11-30 12:56 PM ET | 101779 | `fd8acff1d2707e0056801ac186f616680ec955680d1ff401d4b1835853d9700b` |
| `baseline/2026-11-30/v6-master-scores.csv` | same bytes as appsumo/reports/v6-master-scores.csv | 1110832 | `a82ad9fb75b49bac07e2c7332dc8bd123ed1e190cd272c620b740a11a127b6c0` |
| `baseline/2026-11-30/closest_to_buy.csv` | same bytes as the live closest_to_buy.csv | 2665 | `d350e1f77a48b69cd97d3151946268e4b408c607f37519509477d94ecb8960d2` |

## Catch-up counts (parity baseline)

- seen.json live count field: 942 (updated 2026-11-30)
- v6 master: 1029 rows, Buy=0 Watch=32 Skip=997
- Box SUMMARY.md: 503 new deals (87 main + 416 Radar), listing 942 (506 main + 542 Radar/labs), flagged 598, gone 76, unreadable 0
- First shadow run expectation: ~0 NEW deals

## NCB

Not used in v1. Table creation needs the NoCodeBackend dashboard UI (API key returns 401). This data branch is the state store until a table is created and reviewed.

## v7 seed (Nov 30 2026, 1:30 PM ET)

- `appsumo/reports/v7-master-scores.csv` and `baseline/2026-11-30/v7-proposal-2026-11-30.csv` are byte-identical copies of the box proposal (`sha256 c0a42d28ecf08bbdad656dcee2b571146bb1eee1131a9ab12e6b78ded5a6382e`): 1,029 rows, 8 Buy / 398 Watch / 623 Skip.
- Primary scorer on the shadow job is v7 as of command-center `4f799d023d714d51024aed7e7c3be4c3a51ccb8a`. v6 remains for a verdict diff.

## v7 scoring inputs (Nov 30 2026)

Seeded so `score_v7.py` can reproduce quality lenses from stored deal pages (local files only, no network):

- `appsumo/deal-db/full-reassess/reassess_ALL.csv` (CBDO 15% reviewer blend)
- `appsumo/deal-db/raw/*.json` and `appsumo/deal-db/new/<date>/*.json` (newest copy wins). Markdown briefs omitted. Public AppSumo page extracts; scanned for secrets before the push.
