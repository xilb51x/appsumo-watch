#!/usr/bin/env bash
# Re-fetch and re-score one public AppSumo deal, then upsert that slug to NCB
# when APPSUMO_NCB_WRITE is exactly true.
# No git push. The AppSumo fetch uses the curl allowlist. Notte and BrowserAct are not called.
set -euo pipefail

if [[ "${APPSUMO_INVESTIGATE_ENABLED:-}" != "true" ]]; then
  echo "Investigate is off (APPSUMO_INVESTIGATE_ENABLED is not true); no-op"
  exit 0
fi

slug="${INVESTIGATE_SLUG:-}"
if [[ ! "$slug" =~ ^[a-z0-9-]{1,80}$ ]]; then
  echo "invalid slug" >&2
  exit 1
fi

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
DATA_DIR="${DATA_DIR:?DATA_DIR is required}"
if [[ ! -d "$DATA_DIR/appsumo/deal-db" ]]; then
  echo "appsumo data tree is missing" >&2
  exit 1
fi

export TZ="${TZ:-America/New_York}"
RUN_DATE="$(date +%F)"
RUN_ID="${GITHUB_RUN_ID:-local}"
export RUN_ID
WORK="${INVESTIGATE_WORK:-${RUNNER_TEMP:-/tmp}/investigate-${RUN_ID}}"
rm -rf "$WORK"
mkdir -p "$WORK"
cp -a "$DATA_DIR/appsumo" "$WORK/appsumo"

RUN_DIR="$WORK/runs/${RUN_DATE}/${RUN_ID}"
export RUN_DIR
mkdir -p "$RUN_DIR" "$WORK/appsumo/deal-db/raw"
export EGRESS_LOG="$RUN_DIR/egress.log"
: > "$EGRESS_LOG"

PROXY_LOG="$RUN_DIR/proxy.log"
PROXY_PIDF="$RUN_DIR/proxy.pid"
PROXY_PORTF="$RUN_DIR/proxy.port"
python3 "$ROOT/tools/allowlist_proxy.py" --bind 127.0.0.1 --port 0 \
  --pidfile "$PROXY_PIDF" --portfile "$PROXY_PORTF" --log "$PROXY_LOG" \
  > "$RUN_DIR/proxy.stdout" 2> "$RUN_DIR/proxy.stderr" &
proxy_pid=$!
cleanup() {
  if [[ -n "${proxy_pid:-}" ]]; then
    kill "$proxy_pid" 2>/dev/null || true
  fi
}
publish_logs() {
  if [[ -n "${GITHUB_WORKSPACE:-}" && -d "${RUN_DIR:-}" ]]; then
    mkdir -p "$GITHUB_WORKSPACE/investigate-logs"
    cp -a "$RUN_DIR/." "$GITHUB_WORKSPACE/investigate-logs/" || true
  fi
}
trap 'publish_logs; cleanup' EXIT
for _ in 1 2 3 4 5 6 7 8 9 10; do
  [[ -s "$PROXY_PORTF" ]] && break
  sleep 0.2
done
if [[ ! -s "$PROXY_PORTF" ]]; then
  echo "allowlist proxy failed to start" >&2
  exit 1
fi
export APPSUMO_PROXY="http://127.0.0.1:$(cat "$PROXY_PORTF")"
export APPSUMO_REAL_CURL="${APPSUMO_REAL_CURL:-/usr/bin/curl}"
export PATH="$ROOT/tools/bin:$PATH"
export PYTHONPATH="$ROOT/tools${PYTHONPATH:+:$PYTHONPATH}"
export PYTHONSTARTUP="$ROOT/tools/egress_http.py"

INVESTIGATE_STARTED_ET="$(date -Is)"
export INVESTIGATE_SLUG="$slug"
export INVESTIGATE_OUT="$WORK/appsumo/deal-db/raw/${slug}.json"
python3 "$ROOT/pipeline/fetch_one_deal.py"

python3 "$ROOT/tools/run_v7.py" \
  --appsumo-root "$WORK/appsumo" \
  --scripts "$ROOT/scripts/appsumo" \
  --out "$WORK/appsumo/reports/v7-master-scores.csv" \
  --date "$RUN_DATE"

INVESTIGATE_ENDED_ET="$(date -Is)"
export INVESTIGATE_STARTED_ET INVESTIGATE_ENDED_ET
python3 - << 'PY'
import json, os
run = os.environ["RUN_DIR"]
man = {
    "run_id": os.environ["RUN_ID"],
    "workflow_ref": os.environ.get("GITHUB_WORKFLOW_REF") or "xilb51x/appsumo-watch/.github/workflows/investigate.yml",
    "started_et": os.environ["INVESTIGATE_STARTED_ET"],
    "ended_et": os.environ["INVESTIGATE_ENDED_ET"],
    "fetch_rc": 0,
    "score_v7_rc": 0,
}
path = os.path.join(run, "manifest.json")
with open(path, "w", encoding="utf-8") as f:
    json.dump(man, f, indent=2)
    f.write("\n")
print("wrote manifest")
PY

if [[ "${APPSUMO_NCB_WRITE:-}" != "true" ]]; then
  echo "NCB upsert skipped (APPSUMO_NCB_WRITE is not true)"
  exit 0
fi

unset PYTHONSTARTUP http_proxy https_proxy HTTP_PROXY HTTPS_PROXY ALL_PROXY all_proxy || true
export EGRESS_LOG="$RUN_DIR/ncb-egress.log"
python3 "$ROOT/pipeline/ncb_sync.py" \
  --data-dir "$WORK" \
  --run-id "$RUN_ID" \
  --trigger investigate \
  --only-slug="$slug"
