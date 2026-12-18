# NCB schema: instance `appsumo_watch`

Generated from `SCHEMA` in `pipeline/ncb_sync.py`. A unit test fails if this file and the code disagree, so change both together.

**For whoever creates the tables in the NCB dashboard (Phase 2):** create one instance, suggested name `appsumo_watch`, then the 7 tables below with exactly these column names. NCB adds its own auto `id` to every table; do not add one. Mark the natural key unique where NCB allows it; if it does not, `ncb_sync.py` still never writes duplicates, because it reads current rows and upserts on the key.

Phase 2 applied one rename when the tables were created: `runs.trigger` is a MySQL reserved word, so the column is **`run_trigger`**. Go-live added a second rename: the v7 numeric **`ROUTE`** score is stored as **`route_score`**, because NCB MySQL lowercases column names and `ROUTE` would collide with the `route` string. The dashboard read API maps `route_score` back to `ROUTE`. `name` and `source` were accepted and stay as written below. There is no `created_at` and there are no foreign keys.

## Column types

| Type here | NCB column type |
|---|---|
| text | Text (long text where NCB distinguishes) |
| number | Decimal / float |
| int | Integer |
| bool | Boolean |
| datetime | Text holding an ISO-8601 UTC time `YYYY-MM-DDTHH:MM:SSZ` (or a date `YYYY-MM-DD` where noted). Text sorts correctly and avoids NCB timezone handling. Use a native datetime type only if NCB keeps the string unchanged |

Nullable: every column except the natural key. No column holds a secret, a code, a login method or an email address.

## Tables

### `deals`

One row per slug: the latest facts about the deal.

Natural key: `slug`

| Column | Type | Notes |
|---|---|---|
| `slug` | text | Natural key, unique. Matches `^[a-z0-9-]{1,80}$` |
| `name` | text | |
| `url` | text | AppSumo product page |
| `listing_type` | text | As AppSumo reports it (main, select, original, plus_exclusive, launchpad, ...) |
| `category` | text | AppSumo taxonomy category, else the browse subcategory |
| `theme` | text | v7 theme |
| `price` | number | Browse price (USD) |
| `original_price` | number | From the product page |
| `plus_price` | number | Browse Plus price |
| `refundable_days` | int | From the product page; 0 = non-refundable |
| `average_rating` | number | |
| `review_count` | int | |
| `deal_status` | text | Product page `deal_status` (e.g. Public) |
| `browse_status` | text | `current` or `gone` (seen.json) |
| `is_labs` | bool | True for Radar/Labs |
| `has_ended` | bool | Product page flag |
| `is_ending_soon` | bool | |
| `deadline_et` | text | v7 `deadline_et` text, shown as-is |
| `deadline_iso` | datetime | End date in UTC; null when unknown |
| `first_seen_at` | datetime | Date only (`YYYY-MM-DD`, ET) from seen.json |
| `last_seen_at` | datetime | Date only, as above |
| `last_fetched_at` | datetime | UTC time of the newest product-page fetch; Investigate polls on this |
| `source` | text | `esbrowse_main`, `esbrowse_radar` or `product_page` |
| `vendor_url` | text | From the product page |
| `raw_sha256` | text | sha256 of the product-page JSON used (or of the seen.json entry when none) |
| `tagline` | text | AppSumo's one-line card description (listing `card_description`, else the product page). Max 300 chars, emails scrubbed. Null until the next scan picks it up |
| `overview` | text | Opening of AppSumo's product overview (`overview_text`, else `story_text`, cut at TL;DR). Max 500 chars, emails scrubbed. Feeds the card's second line for deals not in the bundled product facts |

### `deal_details`

One row per slug: long text for the drill-down, kept out of `deals` so list queries stay small. **New table, not in the spec** (needs CTO OK).

Natural key: `slug`

| Column | Type | Notes |
|---|---|---|
| `slug` | text | Natural key, unique |
| `top_reviews_json` | text | Up to 5 reviews: title, created, rating, text (JSON text) |
| `reviews_summary` | text | AppSumo summary text |
| `qa_red_flags_json` | text | JSON list |
| `faq_count` | int | |
| `v6_why` | text | From v6 master `why` |
| `v6_missing_piece` | text | v6 `missing_piece` |
| `v6_argue_against` | text | v6 `argue_against` (v7 has no such column) |
| `v6_refund_or_cancel` | text | v6 `refund_or_cancel` |
| `v6_first_scored` | text | |
| `v6_last_scored` | text | |
| `qa_answers_json` | text | Founder answers (and still-waiting questions) about API or credits, from `deal-db/qa-watch.json` (pipeline/qa_watch.py, public Q&A only). JSON `{checked, answered[≤5], waiting[≤3]}`, emails scrubbed, ≤6000 bytes |

### `scores`

One row per (slug, run_id), written only when a v7 value other than rank changed. Daily rank moves update the latest row in place, so the table grows with real changes, not 1,000+ rows a day. All 37 v7 columns, in order, then the bookkeeping columns. The v7 numeric `ROUTE` score is the column `route_score` (MySQL would otherwise fold it into `route`).

Natural key: `slug`, `run_id`

| Column | Type | Notes |
|---|---|---|
| `rank_v7` | int | |
| `rank_v6` | int | |
| `rank_move` | int | |
| `slug` | text | |
| `name` | text | |
| `url` | text | |
| `plus_price` | number | |
| `v7_verdict` | text | |
| `v7_score` | number | |
| `v7_grade` | text | |
| `verdict_basis` | text | |
| `v6_verdict` | text | |
| `v6_score` | number | |
| `H90_0_90d` | number | |
| `H12_6_12mo` | number | |
| `H36_2_3y` | number | |
| `route_score` | number | v7 `ROUTE` score. Read API maps this back to `ROUTE` |
| `PRODUCE` | number | |
| `GAP` | number | |
| `PASSIVE` | number | |
| `PROOF` | number | |
| `RISK` | number | |
| `BREADTH` | number | |
| `cbdo_potential` | number | |
| `route` | text | |
| `theme` | text | |
| `theme_confidence` | text | |
| `asset_classes` | text | |
| `appsumo_reviews` | int | |
| `appsumo_rating` | number | |
| `listing_type` | text | |
| `budget_fit` | text | |
| `runtime_note` | text | |
| `bots_that_gain` | text | |
| `side_hustle_angle` | text | |
| `owned_in_theme` | text | |
| `deadline_et` | text | |
| `run_id` | text | Part of the natural key (slug, run_id) |
| `scored_at` | datetime | UTC end time of the run |
| `model` | text | Always `v7` |
| `is_latest` | bool | Exactly one true row per slug |
| `score_sha` | text | Hash of all v7 columns except the 3 rank columns |

### `price_history`

A row the first time a deal is seen and whenever `price`, `plus_price` or `original_price` changes.

Natural key: `slug`, `run_id`

| Column | Type | Notes |
|---|---|---|
| `slug` | text | Key part |
| `observed_at` | datetime | UTC run time |
| `price` | number | |
| `plus_price` | number | |
| `original_price` | number | |
| `run_id` | text | Key part |

### `events`

The change feed. Written only when something changed, so re-running a sync adds nothing.

Natural key: `slug`, `kind`, `run_id`, `field`

| Column | Type | Notes |
|---|---|---|
| `slug` | text | |
| `at` | datetime | UTC run time; `new_deal` uses first_seen date |
| `kind` | text | See list below |
| `field` | text | Which field changed (null for new_deal) |
| `old_value` | text | Text |
| `new_value` | text | Text |
| `run_id` | text | |
| `note` | text | |

### `owned_tools`

From `capabilities.csv`, allowlisted columns only (CTO, bridge task 107 C).

Natural key: `name`

| Column | Type | Notes |
|---|---|---|
| `name` | text | Natural key, unique |
| `tier_owned` | text | |
| `plan_limits` | text | |
| `key_features` | text | |
| `api_available` | text | |
| `api_in_ltd` | text | |
| `best_use` | text | |
| `bots` | text | |
| `capability_pool` | text | |
| `usefulness_rerated` | number | |
| `appsumo_url` | text | |
| `vendor_url` | text | |
| `verified_date` | text | |
| `slug` | text | Derived from `appsumo_url` |
| `codes_count` | int | Count only. Read from the stated total in `codes` ("2 total; ...", "4 stacked"); falls back to counting entries. Code values are never imported |
| `license_status` | text | AppSumo license state from `codes`, fixed words only (activated, redeemed, expired, inactive, refunded), e.g. `1 redeemed, 1 expired`. Null when not stated. Added Dec 16 2026 |
| `purchase_date` | datetime | Null until a human fills it |
| `refund_by` | datetime | Null until a human fills it; sync never overwrites it |

### `runs`

One row per pipeline run.

Natural key: `run_id`

| Column | Type | Notes |
|---|---|---|
| `run_id` | text | GitHub Actions run id, unique |
| `workflow` | text | Workflow file name |
| `run_trigger` | text | `schedule`, `dispatch`, `investigate` or `backfill`. Named `run_trigger` because NCB rejected `trigger` (MySQL reserved word) |
| `started_at` | datetime | UTC |
| `finished_at` | datetime | UTC |
| `ok` | bool | All step return codes 0 |
| `new_count` | int | New deals in this run |
| `changed_count` | int | Deals with any changed field |
| `rc_json` | text | Step return codes, JSON |
| `artifact_url` | text | Link to the Actions run |

## Event kinds

`new_deal`, `price_change`, `verdict_change`, `score_change`, `ended`, `reappeared`, `deadline_set`, `investigate_requested`, `investigate_done`, `investigate_failed`.

- `new_deal`: first time a slug appears.
- `price_change`: one event per changed price field; `field` names it.
- `verdict_change` / `score_change`: the latest v7 row changed (verdict first; score only when the verdict is the same).
- `ended`: `browse_status` went to `gone`, or `has_ended` became true. `reappeared`: `gone` back to `current`.
- `deadline_set`: a deal got an end date.
- `investigate_requested`: written by the dashboard `POST /api/investigate` function before it dispatches the workflow.
- `investigate_done`: written by `ncb_sync.py --trigger investigate --only-slug` after that one deal is re-scored. `investigate_failed`: written by the workflow when the fetch or score step fails and `APPSUMO_NCB_WRITE` is exactly `true`.

## Parity rule (acceptance test 1)

Compare `scores` rows with `is_latest = true` from runs with `run_trigger` in (`schedule`, `backfill`) against `v7-master-scores.csv` on `appsumo-data`: same slug set, same `v7_verdict` and `v7_score`, same counts by verdict. Investigate rows are excluded (CTO, bridge task 107 B).

## Expected size [ESTIMATE]

About 1,050 `deals`, `deal_details` and first `scores` rows at backfill, plus a few dozen score, price and event rows a day after that.

## Never stored

`capabilities.csv` columns `codes` (count only), `auth`, `sign_in_methods`, `access_notes`, and every other column not listed under `owned_tools`. Email addresses and `<proxied-alias-redacted>` placeholders are replaced with `[redacted]` in any text that is imported. That scrub covers `owned_tools` and every free-text column on `deal_details` (top reviews, `reviews_summary`, Q&A red flags, and the v6 text columns).

### `scores_v8`

v8.1 shadow scores (deterministic scorer, `model` = `v8.1`). One current row per slug. When `score_sha` changes and the current row has an NCB `id`, that row is updated in place (`run_id`, `scored_at`, `score_sha`, and the changed columns; `is_latest` stays true). A new slug is created. An unchanged `score_sha` is a no-op, or a prefix repair when stored text was cut short. Older `is_latest` false rows are left as they are. Written after the core sync only when the repo variable `APPSUMO_NCB_V8_WRITE` is exactly `true`; a rejected create or update is retried with string columns cut to 255, 100, then 50 characters and otherwise skipped, so one bad row never stops the batch. `top_stream` is the first id in `potential_streams`; `delayed_unlock` is true when `credit_model` contains `delayed_unlock`. Runtime is a label only (t878u). Column spec: `ncb-scores-v8-PROPOSED.md`. The stored natural key is still `slug`, `run_id`; an in-place update moves `run_id` on the same `id`.

Natural key: `slug`, `run_id`

| Column | Type | Notes |
|---|---|---|
| `slug` | text | |
| `run_id` | text | |
| `name` | text | |
| `v8_verdict` | text | |
| `v8_score` | number | |
| `confidence` | text | |
| `why` | text | |
| `primary_function` | text | |
| `tag_source` | text | |
| `functions` | text | |
| `owned_overlap_primary` | text | |
| `potential_streams` | text | |
| `top_stream` | text | |
| `opportunity` | text | |
| `rtm_fit` | bool | |
| `runtime_model` | text | |
| `credit_model` | text | |
| `delayed_unlock` | bool | |
| `entry_tier` | text | |
| `best_value_tier` | text | |
| `minimum_viable_tier` | text | |
| `best_own_use_tier` | text | |
| `best_resale_tier` | text | |
| `resale_signal` | text | |
| `h90` | number | |
| `h12` | number | |
| `h36` | number | |
| `route_score` | number | |
| `gap` | number | |
| `potential` | number | |
| `produce` | number | |
| `passive` | number | |
| `econ` | number | |
| `proof` | number | |
| `risk` | number | |
| `breadth` | number | |
| `reviews` | int | |
| `rating` | number | |
| `deadline_et` | text | |
| `scored_at` | datetime | |
| `model` | text | |
| `is_latest` | bool | |
| `score_sha` | text | |
