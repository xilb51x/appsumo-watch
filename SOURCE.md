# Script source pin

All pipeline scripts are byte-identical copies of `xilb51x/command-center` `bots/appsumo-watch` at `c17d8e2f9e18aae5e8c3e87574f836e76a7ebddf`.
They were also byte-identical to the live box copies (including the three scripts restored from the Nov 12 offload on Nov 30).

| File | bytes | md5 |
|---|---:|---|
| `scripts/appsumo/v6/score_new_v6.py` | 20556 | `29f1192b53e899cad3c9bea9a2fcad85` |
| `scripts/appsumo/v6/rescore_v6.py` | 15244 | `4b422d90017067f194936785feb565e1` |
| `scripts/appsumo/deal-db/backtest-2026-10-29/closest_to_buy.py` | 2598 | `1f3388e004bbae243d384ae9069901e9` |
| `scripts/appsumo/deal-db/asdeal.py` | 11494 | `7437c573c88a84ca3041fce884288c64` |
| `scripts/appsumo/deal-db/review_new.py` | 19997 | `43dc9bbe5dca1723b9d2e889a7916200` |
| `scripts/appsumo/deal-db/score.py` | 9545 | `b94ef1979fac3ff116f67120595dae82` |
| `scripts/appsumo/deal-db/score_v4.py` | 24640 | `c9164a96c5128d434a3d37da2e89a9df` |
| `scripts/appsumo/deal-db/judgments.py` | 59925 | `2e4a77887335eec5944d93eaf2910f73` |
| `scripts/knowledge-technology-snippets/appsumo_prefilter.py` | 4963 | `534a842fde299e25efaa5904ed5bb729` |

Live `/workspace/appsumo` was not modified. Capabilities.csv is not in this branch; the redacted command-center copy is on `appsumo-data`.

## v7 (primary scorer as of Nov 30 2026)

Copied from `xilb51x/command-center` `bots/appsumo-watch/scripts/appsumo/v7/` at `51d31d833381b2deb316f23069ea0fbdae76399c` (CTO PASS). Byte-identical to the box review copies.

| File | bytes | md5 |
|---|---:|---|
| `scripts/appsumo/v7/score_v7.py` | 14006 | `dbe1354978e3805aafc49c036b0d1e6c` |
| `scripts/appsumo/v7/local_runtime.py` | 1187 | `bcbf49b77fda7886bfb515223301b81c` |
| `scripts/appsumo/v7/test_local_runtime.py` | 2243 | `774a0c8cd99d04b5368c594eb0043dc5` |
| `scripts/appsumo/v7/common.py` | 1755 | `7e5a0a8afb788eca8d31d0ea9d9f9e3e` |
| `scripts/appsumo/v7/make_summary.py` | 9742 | `6a7b5a0718473e1dc3f251afd794b53d` |
| `scripts/appsumo/v7/diagnose.py` | 7050 | `6f7edd7d66ea574ac0118dfa16a132cd` |
| `scripts/appsumo/v7/SUMMARY.md` | 16630 | `6332e125beda00e87ecb4b94e1948633` |
| `scripts/appsumo/v7/DIAGNOSIS-2026-11-30.md` | 4464 | `d4279ab8966716aa7c23b49392738909` |

v7 also Skips deals that need a local runtime (desktop agent or local Chrome extension, e.g. ZeroWork, ChromePilot) with reason `needs_local_runtime`.

The v7 proposal CSV is not in this branch; it is seeded on `appsumo-data` as `appsumo/reports/v7-master-scores.csv`.
