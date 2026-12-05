# scores_v8: v8.2 cost / plan-lock / overlap gate columns (optional; written only when APPSUMO_NCB_V8_GATES=true)

Source: SPEC-v8.2-cost-lock-gates.md (James Dec 4 2026, after Structura). `score_v8_2.py` already appends these to the catalog CSV; `ncb_sync.py` maps explicit
columns, so the extra CSV columns are ignored until you add them in NCB (Manage Tables, `scores_v8`, Add Column; all nullable and additive) and extend the mapping.

| Column | NCB type | Notes |
|---|---|---|
| `ai_key_requirement` | varchar(16) | `included`, `byok_required`, `byok_optional`, `none_needed`; `pending` only until verified (pending caps at Watch) |
| `ai_key_providers` | varchar(80) | pipe-separated provider names (lowercase) |
| `ai_key_note` | varchar(255) | writer clips to 255 bytes |
| `ai_key_source` | varchar(300) | https URL(s) that prove it |
| `feature_plan_lock` | varchar(255) | `feature:kind:plan; ...` or `none`. kind = other_plan, not_in_ltd, ltd_tier, not_live |
| `feature_plan_lock_quote` | varchar(400) | source quote for the hard locks |
| `overlap_level` | varchar(8) | `heavy`, `partial`, `light`, `none` |
| `overlap_tools` | varchar(255) | pipe-separated owned tool names |
| `gate_status` | varchar(10) | `verified` or `pending` |
| `gate_cap` | varchar(8) | highest verdict the gates allow (`Watch`, `Skip`) or empty |
| `gate_reasons` | varchar(500) | plain English, what James reads |
| `gate_flags` | varchar(500) | non-capping notes (usage costs, tier-only features) |

After the columns exist in the NCB UI: set repo variable `APPSUMO_NCB_V8_GATES=true` (with `APPSUMO_NCB_V8_API=true` already set). Unset it to stop writing them; the columns are additive and nullable. Verdict caps and reasons already reach NCB without them (`v8_verdict`, `why`).
