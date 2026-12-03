"""api_scoring_v8_2.py - single source of truth for the v8.2 API lens. PURE: no network, no subprocess, no AI. Imported by score_v8_2.py and by verify_api.py.
api_status enum (James, Dec 2 2026: "there should never be an unknown API ... its either there or it isn't"): exactly five values.
A deal that has not been verified yet has NO api_status (None / empty) and is a pipeline state (`api_verify_state = pending`), never a published badge.
"""
import json, os, datetime as dt

STATUSES = ('api_and_mcp', 'api', 'mcp', 'webhook_only', 'no_api')
# Dec 3 2026 recalibration (James: API weight 15% -> 8%, bases lowered so the lens no longer saturates at 5.0 for any API tool). Max with the entry-tier bonus: api_and_mcp 5.0, api 4.0.
BASE = {'api_and_mcp': 4.5, 'api': 3.5, 'mcp': 3.5, 'webhook_only': 2.0, 'no_api': 0.0}          # 0-5, same scale as every v8 lens
BOT_UNUSABLE_CAP = 1.5     # MCP/API a bot cannot drive (OAuth/interactive only)
LABEL = {'api_and_mcp': 'REST API + MCP', 'api': 'REST API', 'mcp': 'MCP', 'webhook_only': 'Webhooks/Zapier/Make', 'no_api': 'No API'}
LTD_ACCESS = ('confirmed', 'not_stated', 'excluded')   # does the AppSumo lifetime deal itself include it?
PRICE_FACTOR = float(os.environ.get('APPSUMO_PRICE_FACTOR', '1.0'))   # 1.0 = AppSumo list price. 0.81 was the Black Friday stack only; use 0.90 only once the Plus discount is confirmed.
TTL_DAYS = 30
DEFAULT_CACHE = os.environ.get('APPSUMO_API_CACHE', os.path.join(os.environ.get('APPSUMO_ROOT', '/workspace/appsumo'), 'v8', 'api-verified-cache.json'))

def status_of(kinds):
    """kinds: set of 'api','mcp','hook' -> enum value or None (None = nothing found, NOT 'no_api')."""
    a, m, h = 'api' in kinds, 'mcp' in kinds, 'hook' in kinds
    return 'api_and_mcp' if a and m else 'api' if a else 'mcp' if m else 'webhook_only' if h else None

def score_api(status, unlock_idx=0, prices=None, ltd_access='confirmed', bot_usable=True, tier_assumed=False, conflict=False):
    """0-5. +0.5 on the entry tier; -0.5 if the unlock tier costs > 2.5x the entry tier; 0 if the tier is only assumed;
    -0.5 conflicting page text; -1.0 when the vendor has it but the AppSumo page does not say the LTD includes it;
    MCP a bot cannot drive (OAuth/interactive only) is capped at BOT_UNUSABLE_CAP (1.5); clamped 0-5. no_api is always 0."""
    if status not in BASE: raise ValueError(f'invalid api_status {status!r}')
    if status == 'no_api' or ltd_access == 'excluded': return 0.0
    prices = prices or [1.0]
    entry = max(1.0, float(prices[0])); idx = min(max(0, unlock_idx or 0), len(prices) - 1)
    adj = 0.0 if tier_assumed else (0.5 if idx == 0 else 0.0 if float(prices[idx]) / entry <= 2.5 else -0.5)
    if conflict: adj -= 0.5
    if ltd_access == 'not_stated': adj -= 1.0
    s = max(0.0, min(5.0, BASE[status] + adj))
    if not bot_usable: s = min(s, BOT_UNUSABLE_CAP)
    return round(s, 2)

def load_cache(path=None):
    """verified records written by verify_api.py: {slug: record}. Missing file -> {}. Only records with a valid 5-value api_status are returned."""
    path = path or DEFAULT_CACHE
    try: raw = json.load(open(path))
    except Exception: return {}
    recs = raw.get('records', raw) if isinstance(raw, dict) else {}
    return {s: r for s, r in recs.items() if isinstance(r, dict) and r.get('api_status') in STATUSES and not r.get('retry_needed')}

def is_stale(rec, today=None):
    try: d = dt.date.fromisoformat(str(rec['api_verified_at'])[:10])
    except Exception: return True
    return ((today or dt.date.today()) - d).days > TTL_DAYS
