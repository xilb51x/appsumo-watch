# SPEC v8.2 gates: AI-key cost, feature/plan lock, owned overlap (Dec 4 2026)

## Why
Structura was bought as Test 75.3 (3 codes). Missed: (1) its lifetime deal is BYOK-only (you bring and pay for an OpenAI, Gemini or Claude API key; no Grok), and James pays Claude, ChatGPT and
Grok consumer subscriptions that include no API keys; (2) Assistant access is on Structura's Cloud plan, not the lifetime deal. Both are hidden costs/locks, so they must be hard gates, not soft flags.

## The three gates (module `cost_lock_gates.py`, hand-verified records in `overrides_gates_v8_2.py`)
1. **AI key cost** `ai_key_requirement` in `included | byok_required | byok_optional | none_needed` (+ `ai_key_providers`). BYOK-only with no included credits = hidden recurring cost.
   - `byok_required`: cap Watch (69.9) with "needs a separately billed OpenAI/Claude API key you don't have". Cap Skip when the tool adds nothing beyond the AI output (POTENTIAL < 3, GAP < 3, or heavy overlap).
   - `byok_optional` (one feature uses your key, rest included): flag only.
2. **Plan lock** `feature_plan_lock`: key features (API, MCP, webhooks, assistant/agents, integrations/automation) locked to another plan.
   Kinds: `other_plan` (Cloud/SaaS/Enterprise) and `not_in_ltd` (vendor has it, the AppSumo deal does not list it) = hard, cap Watch when the feature is core.
   `ltd_tier` (needs a higher LTD tier; price shown) and `not_live` = flag. Non-core locks (white label, video, SSO, seats, priority support) = flag. Every lock carries a source quote and URL.
3. **Overlap** `overlap_level` + named owned tools (from `capabilities.csv`, via the scorer's coverage math): GAP <= 1.5 heavy, <= 3.9 partial. Heavy and not clearly better = cap Watch (Skip if BYOK). Partial = flag with tool names.

Never unknown: resolution order = hand-verified override -> verified cache (`gates-verified-cache.json`, written by `build_dossier.py --write-gates-cache`) -> definitive AppSumo text -> `pending`.
`pending` caps Buy/Test at Watch ("gate not verified yet"), the same discipline as the API lens. Gates apply after the hand audit, so a hand audit can never lift a deal above them.

## Wiring
- `score_v8_2.py`: resolves the gates, adds the cap + FLAG lines to `why`, passes `gates` to `auto_verify`, re-applies after the hand audit, adds 12 CSV columns (see `pipeline/schema/ncb-scores-v8-2-gate-columns.md`; NCB columns are proposed only).
- `verify_deal.py`: `auto_verify(..., gates=)` hard-fails with `gate: <reason>` and caps the verdict.
- `build_dossier.py`: crawls vendor pricing/docs/FAQ/features pages for AI-key terms and locks before scoring, adds dossier section "7. Hidden costs & plan locks", `--write-gates-cache`.
- Tests: `test_gates_v8_2.py` (27 tests, incl. the Structura fixture `fixtures/structura-2026-12-04.json`, which must stay at or below Watch even with no override); CI step added.
  `test_v8_2.py::test_regex_tag_discount...` now gives its two synthetic deals a verified clean gate record (an unverified gate would otherwise cap both at Watch).

## Operational notes
- First run after merge: every Buy/Test candidate without a verified record drops to Watch until `build_dossier.py --write-gates-cache` (or a hand override) resolves it. That is intended.
- Offline backtest on the 1,028-deal catalog (Dec 4 data): Buy 3 -> 3, Test 4 -> 1, Watch 533 -> 526, Skip 465 -> 475 (10 Watch -> Skip, all BYOK-required with no other value).
- Unverified claim: Structura "Assistant access is Cloud-only" comes from Tool Manager's signed-in portal check (`knowledge/tools/catalog/structura.md`); no public AppSumo/vendor page states it. The BYOK-only finding is public-page verified.
