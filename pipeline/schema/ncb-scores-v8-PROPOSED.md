# PROPOSED NCB table `scores_v8` (instance `778050_appsumo_watch`)

Status: **not created**. NCB tables and columns can only be added in the NCB web dashboard (Manage Tables → Add Table / Add Column); there is no schema API. Until this table exists, `ncb_sync.py` does not write v8.1 and the dashboard cannot show v8.1 cards. Source of the values: `appsumo-data:appsumo/reports/v8-master-scores.csv` (written daily by `appsumo-prefilter-shadow`, v8.1 = command-center `666b7ac`).

Same conventions as `ncb-schema.md`: NCB adds `id`; every column nullable except the key; NCB lowercases names, so the v8 `ROUTE` lens is `route_score`. Text = long text. Natural key: `slug`, `run_id`. One `is_latest = true` row per slug.

| Column | Type | From CSV / rule |
|---|---|---|
| `slug` | text (VARCHAR 80) | key part |
| `run_id` | text (VARCHAR 40) | key part, Actions run id |
| `name` | text | |
| `v8_verdict` | text (VARCHAR 10) | Buy / Test / Verify / Watch / Owned / Skip |
| `v8_score` | decimal | |
| `confidence` | text | Proven / Thin / Unproven |
| `why` | long text | caps and flags, incl. `LABEL runtime ...` |
| `primary_function` | text | |
| `tag_source` | text | verified / regex |
| `functions` | long text | `|`-separated |
| `owned_overlap_primary` | long text | |
| `potential_streams` | long text | `id score: model` list (passive-income and `rtm_*` streams) |
| `top_stream` | text | first stream id (derived) |
| `opportunity` | text | stream group, e.g. `rtm_ops`, `smb_whitelabel` |
| `rtm_fit` | boolean | |
| `runtime_model` | text | cloud / hybrid / local_only / browser_extension — **label only** (t878u) |
| `credit_model` | text | e.g. `monthly_refill`, `one_time_pool`, `+delayed_unlock` |
| `delayed_unlock` | boolean | derived: `credit_model` contains `delayed_unlock` (Day-60 unlock flag) |
| `entry_tier` | text | `Name $price` |
| `best_value_tier` | text | |
| `minimum_viable_tier` | text | |
| `best_own_use_tier` | text | |
| `best_resale_tier` | text | white-label / resale tier, empty when none |
| `resale_signal` | text | strong / weak / text / none |
| `h90`, `h12`, `h36` | decimal | horizons |
| `route_score`, `gap`, `potential`, `produce`, `passive`, `econ`, `proof`, `risk`, `breadth` | decimal | lenses |
| `reviews` | integer | |
| `rating` | decimal | |
| `deadline_et` | text | |
| `scored_at` | text | ISO UTC |
| `model` | text | `v8.1` |
| `is_latest` | boolean | |
| `score_sha` | text | hash of the v8 columns |

Expected size: ~1,032 rows at backfill, then only changed rows per run (same rule as `scores`).

After the table exists: add it to `SCHEMA` in `ncb_sync.py` behind a new repo variable `APPSUMO_NCB_V8_WRITE` (default off), backfill once from the branch, then ship the dashboard card change as **one** Netlify production deploy (t887u).
