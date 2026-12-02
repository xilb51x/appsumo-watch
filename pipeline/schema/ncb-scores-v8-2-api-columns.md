# scores_v8: v8.2 API columns (instance `778050_appsumo_watch`)

Source: AppSumo Watch v8.2 spec (SPEC-v8.2-api-and-detail-cleanup.md) section 6 (James Dec 2 2026: no `unknown` API status).
NCB has no schema API, so these are added in the NCB dashboard (Manage Tables, `scores_v8`, Add Column). All nullable, additive;
no existing column is dropped or renamed. `route_score` stays (null on v8.2 rows; the v8.1 ROUTE lens is now `route_gate`).

| Column | NCB type | Notes |
|---|---|---|
| `api_status` | varchar(16) | `api_and_mcp`, `api`, `mcp`, `webhook_only`, `no_api`; null only while pending |
| `api_score` | decimal(3,2) | 0 to 5 |
| `api_score_100` | int | round(api_score x 20) |
| `api_unlock_tier` | varchar(80) | |
| `api_tier_price` | decimal(10,2) | |
| `api_note` | varchar(255) | writer clips to 255 bytes |
| `api_source` | varchar(300) | https URL that proves the status |
| `api_verified_at` | date | writer sends YYYY-MM-DD |
| `api_ltd_access` | varchar(12) | `confirmed`, `not_stated`, `excluded` |
| `api_basis` | varchar(40) | |
| `api_verify_state` | varchar(8) | `verified` or `pending` |
| `route_gate` | decimal(3,2) | cap gate only, no weight |
| `verdict_pre_owned` | varchar(12) | |
| `scoring_version` | varchar(8) | `v8.2` |

Cutover (after the columns exist): repo variables `APPSUMO_NCB_V8_API=true` and `APPSUMO_V8_MODEL=v8.2`, then dispatch
`appsumo-prefilter-shadow`. Rollback: unset both variables (the next run writes v8.1 rows again, new `is_latest`).
`ncb_sync.py` refuses to write a v8.2 CSV while `APPSUMO_NCB_V8_API` is not `true`, so no v8.2 row can lack its API fields.
