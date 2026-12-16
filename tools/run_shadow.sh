#!/usr/bin/env bash
# AppSumo Watch daily prefilter — SHADOW runner for GitHub Actions.
# Never calls gate_loop, Pushover, inbox hooks, or any notifier.
# Uses unmodified pipeline scripts (command-center c17d8e2) via a /workspace layout shim.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
DATA_DIR="${DATA_DIR:-$ROOT/data}"
DATE_IN="${DATE_IN:-}"          # YYYY-MM-DD or empty = today ET
COMMIT_DATA="${COMMIT_DATA:-true}"
SHADOW="${SHADOW:-1}"
export TZ="${TZ:-America/New_York}"
export SHADOW=1
export SHADOW_MODE=1

if [[ "${APPSUMO_PREFILTER_SHADOW:-}" == "false" ]]; then
  echo "APPSUMO_PREFILTER_SHADOW=false; no-op (workflow disabled, not deleted)"
  exit 0
fi
if [[ "$SHADOW" != "1" ]]; then
  echo "REFUSE: this runner only operates in SHADOW=1" >&2
  exit 2
fi

# Hard refuse notifier / live-hook env (t701u). Names only; values never printed.
for v in PUSHOVER_TOKEN PUSHOVER_USER PUSHOVER_API_TOKEN RESEND_API_KEY \
         GROK_INBOX_HOOK GROK_INBOX_SECRET GATE_LOOP_URL SLACK_WEBHOOK_URL \
         NTFY_URL TELEGRAM_BOT_TOKEN; do
  if [[ -n "${!v:-}" ]]; then
    echo "REFUSE: $v is set; shadow must not have notifier credentials" >&2
    exit 2
  fi
done

need() { command -v "$1" >/dev/null || { echo "missing $1" >&2; exit 2; }; }
need python3
need sudo
need curl

ET_TODAY="$(date +%F)"
RUN_DATE="${DATE_IN:-$ET_TODAY}"
if [[ ! "$RUN_DATE" =~ ^[0-9]{4}-[0-9]{2}-[0-9]{2}$ ]]; then
  echo "invalid date: $RUN_DATE" >&2
  exit 2
fi

RUN_ID="${GITHUB_RUN_ID:-local-$(date +%Y%m%d%H%M%S)}"
RUN_DIR="${DATA_DIR}/runs/${RUN_DATE}/${RUN_ID}"
mkdir -p "$RUN_DIR"
export EGRESS_LOG="$RUN_DIR/egress.log"
: > "$EGRESS_LOG"
echo "$RUN_DATE" > "$RUN_DIR/date.txt"

# ---- layout shim: unmodified scripts expect /workspace/appsumo and the snippets path ----
if [[ ! -d /workspace/appsumo ]] || [[ ! -w /workspace/appsumo ]]; then
  sudo mkdir -p /workspace/appsumo /workspace/knowledge/technology/snippets
  sudo chown -R "$(id -u):$(id -g)" /workspace/appsumo /workspace/knowledge
fi
# Reset the working tree from the data-branch seed, then overlay scripts from this checkout.
rsync -a --delete \
  --exclude 'v6/' \
  --exclude 'v7/' \
  --exclude 'v8/' \
  --exclude 'deal-db/*.py' \
  --exclude 'deal-db/backtest-2026-10-29/*.py' \
  --exclude 'deal-db/__pycache__/' \
  --exclude 'v6/__pycache__/' \
  "${DATA_DIR}/appsumo/" /workspace/appsumo/
mkdir -p /workspace/appsumo/v6 \
         /workspace/appsumo/deal-db/backtest-2026-10-29 \
         /workspace/appsumo/reports \
         /workspace/appsumo/deal-db/new
# Overlay vendored scripts (main branch, c17d8e2 pin)
rsync -a "$ROOT/scripts/appsumo/v6/" /workspace/appsumo/v6/
rsync -a "$ROOT/scripts/appsumo/deal-db/asdeal.py" \
         "$ROOT/scripts/appsumo/deal-db/review_new.py" \
         "$ROOT/scripts/appsumo/deal-db/score.py" \
         "$ROOT/scripts/appsumo/deal-db/score_v4.py" \
         "$ROOT/scripts/appsumo/deal-db/judgments.py" \
         /workspace/appsumo/deal-db/
rsync -a "$ROOT/scripts/appsumo/deal-db/backtest-2026-10-29/closest_to_buy.py" \
         /workspace/appsumo/deal-db/backtest-2026-10-29/
rsync -a "$ROOT/scripts/knowledge-technology-snippets/appsumo_prefilter.py" \
         /workspace/knowledge/technology/snippets/appsumo_prefilter.py
mkdir -p /workspace/appsumo/v7
rsync -a "$ROOT/scripts/appsumo/v7/" /workspace/appsumo/v7/
chmod +x /workspace/knowledge/technology/snippets/appsumo_prefilter.py \
         /workspace/appsumo/deal-db/review_new.py \
         /workspace/appsumo/v6/score_new_v6.py

# v8.2 cost/plan-lock gate cache lives on the data branch at appsumo/v8/gates-verified-cache.json.
# The rsync above excludes v8/ (local scorer work). Copy only this file so the daily v8.2 scorer
# can apply verified records; deals without a record stay pending and cap at Watch.
if [[ -f "$DATA_DIR/appsumo/v8/gates-verified-cache.json" ]]; then
  mkdir -p /workspace/appsumo/v8
  cp -a "$DATA_DIR/appsumo/v8/gates-verified-cache.json" /workspace/appsumo/v8/gates-verified-cache.json
fi
export APPSUMO_GATES_CACHE="${APPSUMO_GATES_CACHE:-/workspace/appsumo/v8/gates-verified-cache.json}"


# Snapshot hashes before the run
python3 - << PY
import hashlib, pathlib
p = pathlib.Path("/workspace/appsumo/deal-db/scores.json")
h = hashlib.sha256(p.read_bytes()).hexdigest() if p.exists() else ""
pathlib.Path("$RUN_DIR/scores.json.sha256.before").write_text(h + "\n")
print("scores.json sha256 before:", h)
PY

# ---- egress: allowlist CONNECT proxy + curl wrapper on PATH ----
PROXY_LOG="$RUN_DIR/proxy.log"
PROXY_PIDF="$RUN_DIR/proxy.pid"
PROXY_PORTF="$RUN_DIR/proxy.port"
python3 "$ROOT/tools/allowlist_proxy.py" --bind 127.0.0.1 --port 0 \
  --pidfile "$PROXY_PIDF" --portfile "$PROXY_PORTF" --log "$PROXY_LOG" \
  > "$RUN_DIR/proxy.stdout" 2>"$RUN_DIR/proxy.stderr" &
# wait for port file
for i in 1 2 3 4 5 6 7 8 9 10; do
  [[ -s "$PROXY_PORTF" ]] && break
  sleep 0.2
done
if [[ ! -s "$PROXY_PORTF" ]]; then
  echo "allowlist proxy failed to start" >&2
  cat "$RUN_DIR/proxy.stderr" >&2 || true
  exit 2
fi
PROXY_PORT="$(cat "$PROXY_PORTF")"
export APPSUMO_PROXY="http://127.0.0.1:${PROXY_PORT}"
export APPSUMO_REAL_CURL="/usr/bin/curl"
export PATH="$ROOT/tools/bin:$PATH"
export PYTHONPATH="$ROOT/tools${PYTHONPATH:+:$PYTHONPATH}"
# Load Python HTTP guard in this process and children via sitecustomize-equivalent
export PYTHONSTARTUP="$ROOT/tools/egress_http.py"

cleanup() {
  if [[ -f "$PROXY_PIDF" ]]; then
    kill "$(cat "$PROXY_PIDF")" 2>/dev/null || true
  fi
}
trap cleanup EXIT

# Confirm the wrapper is first on PATH
WRAPPER="$(command -v curl)"
if [[ "$WRAPPER" != "$ROOT/tools/bin/curl" ]]; then
  echo "curl wrapper not first on PATH: $WRAPPER" >&2
  exit 2
fi

# ---- run the --run pipeline (review_new + score_new_v6 + prefilter) ----
# Drive it the same way the box does, but capture each stage so compare can see rcs.
# appsumo_prefilter.py --run already chains review_new + score_new_v6; we also
# record the same command's output. A second pass of those writers is avoided
# by letting prefilter be the only --run invocation.
PREFILTER="/workspace/knowledge/technology/snippets/appsumo_prefilter.py"
set +e
START_TS="$(date -Is)"
python3 "$PREFILTER" --run --date "$RUN_DATE" > "$RUN_DIR/prefilter.out" 2> "$RUN_DIR/prefilter.err"
PRE_RC=$?
END_TS="$(date -Is)"
set -e
echo "$PRE_RC" > "$RUN_DIR/prefilter.rc"
# AW-14: a crashed v6 scorer is non-fatal for prefilter (it only prints WARN), which hid a 9-day outage where no new deal
# was scored. Surface it as a loud GitHub error annotation (the run still finishes so the data branch keeps the pages).
if grep -q "WARN score_new_v6.py failed" "$RUN_DIR/prefilter.out" 2>/dev/null; then
  echo "::error title=score_new_v6 failed::New deals were NOT scored this run. See prefilter.out in the run artifact."
  echo "score_new_v6_failed" > "$RUN_DIR/score_v6_failed.marker"
fi

# prefilter --run hides review_new stdout (capture_output). Recover counts from INDEX.md later.
# Extract score lines already in prefilter.out. Write a pointer file if review failed.
if [[ "$PRE_RC" -ne 0 ]]; then
  echo "prefilter failed rc=$PRE_RC" >&2
  tail -n 40 "$RUN_DIR/prefilter.out" "$RUN_DIR/prefilter.err" >&2 || true
fi

# Local-only closest_to_buy (no network). Today's box catch-up also refreshed this CSV.
set +e
python3 /workspace/appsumo/deal-db/backtest-2026-10-29/closest_to_buy.py \
  > "$RUN_DIR/closest_to_buy.out" 2> "$RUN_DIR/closest_to_buy.err"
echo $? > "$RUN_DIR/closest_to_buy.rc"
set -e

# v7 primary re-rank of the (possibly updated) v6 master. Local files only.
set +e
python3 "$ROOT/tools/run_v7.py" \
  --appsumo-root /workspace/appsumo \
  --scripts "$ROOT/scripts/appsumo" \
  --out /workspace/appsumo/reports/v7-master-scores.csv \
  --date "$RUN_DATE" \
  > "$RUN_DIR/score_v7.out" 2> "$RUN_DIR/score_v7.err"
echo $? > "$RUN_DIR/score_v7.rc"
set -e
if [[ "$(cat "$RUN_DIR/score_v7.rc")" -ne 0 ]]; then
  echo "score_v7 failed" >&2
  tail -n 40 "$RUN_DIR/score_v7.out" "$RUN_DIR/score_v7.err" >&2 || true
fi

# v8 shadow column: v8.1 (Dec 1 2026) or v8.2 when APPSUMO_V8_MODEL=v8.2 (James Dec 2 2026).
V8_MODEL="${APPSUMO_V8_MODEL:-v8.1}"
if [[ "$V8_MODEL" != "v8.2" ]]; then V8_MODEL="v8.1"; fi
export V8_MODEL
# v8.1 shadow column (James approved Dec 1 2026). Local files only. Non-fatal: v7 stays primary
# for NCB/parity until the NCB scores_v8 table exists; the rc is recorded in the manifest.
set +e
python3 "$ROOT/tools/run_v8.py" \
  --appsumo-root /workspace/appsumo \
  --scripts "$ROOT/scripts/appsumo" \
  --out /workspace/appsumo/reports/v8-master-scores.csv \
  --date "$RUN_DATE" \
  --model "$V8_MODEL" \
  > "$RUN_DIR/score_v8.out" 2> "$RUN_DIR/score_v8.err"
echo $? > "$RUN_DIR/score_v8.rc"
set -e
if [[ "$(cat "$RUN_DIR/score_v8.rc")" -ne 0 ]]; then
  echo "score_v8 failed (non-fatal shadow column)" >&2
  tail -n 40 "$RUN_DIR/score_v8.out" "$RUN_DIR/score_v8.err" >&2 || true
fi

# AppSumo Q&A watch: founder answers about API/credits on open deals. Public pages only, never posts.
# On by default; set repo variable APPSUMO_QA_WATCH=false to turn it off. Non-fatal.
if [[ "${APPSUMO_QA_WATCH:-}" != "false" ]]; then
  set +e
  python3 "$ROOT/pipeline/qa_watch.py" \
    --appsumo-root /workspace/appsumo \
    --scripts "$ROOT/scripts/appsumo" \
    --date "$RUN_DATE" \
    > "$RUN_DIR/qa_watch.out" 2> "$RUN_DIR/qa_watch.err"
  echo $? > "$RUN_DIR/qa_watch.rc"
  set -e
  tail -n 1 "$RUN_DIR/qa_watch.out" || true
fi

# Copy INDEX / stdout pointers
INDEX="/workspace/appsumo/deal-db/new/${RUN_DATE}/INDEX.md"
if [[ -f "$INDEX" ]]; then
  mkdir -p "$RUN_DIR/new"
  cp -a "$INDEX" "$RUN_DIR/new/INDEX.md"
fi

# ---- compare vs frozen box baseline ----
COMPARE_JSON="$RUN_DIR/compare.json"
set +e
python3 "$ROOT/tools/compare_shadow.py" \
  --baseline-dir "${DATA_DIR}/baseline/2026-11-30" \
  --appsumo-root /workspace/appsumo \
  --run-dir "$RUN_DIR" \
  --expect-new 0 \
  --out "$COMPARE_JSON"
CMP_RC=$?
set -e

# Manifest (no secrets)
python3 - << PY
import json, os, hashlib, pathlib, datetime
run = pathlib.Path("$RUN_DIR")
def sha(p):
    p = pathlib.Path(p)
    if not p.exists():
        return None
    h = hashlib.sha256()
    with p.open("rb") as f:
        for c in iter(lambda: f.read(65536), b""):
            h.update(c)
    return h.hexdigest()
def rc(name):
    f = run / name
    return int(f.read_text().strip()) if f.exists() else None
man = {
    "mode": "shadow",
    "run_id": "$RUN_ID",
    "run_date_et": "$RUN_DATE",
    "started_et": "$START_TS",
    "ended_et": "$END_TS",
    "prefilter_rc": rc("prefilter.rc"),
    "closest_to_buy_rc": rc("closest_to_buy.rc"),
    "score_v7_rc": rc("score_v7.rc"),
    "score_v8_rc": rc("score_v8.rc"),
    "compare_rc": $CMP_RC,
    "source_commit_pin_v6": "c17d8e2f9e18aae5e8c3e87574f836e76a7ebddf",
    "source_commit_pin_v7": "20db6280c0b07abe721f4646ce2d2144bf9c25b8",
    "source_commit_pin_v8": "666b7ac3c9eb064739c8fc3e45f4380c55014455",
    "shadow_scorers": ["$V8_MODEL"],
    "primary_scorer": "v7",
    "github_sha": os.environ.get("GITHUB_SHA"),
    "workflow_ref": os.environ.get("GITHUB_WORKFLOW_REF") or os.environ.get("GITHUB_REF"),
    "sha256": {
        "seen.json": sha("/workspace/appsumo/deal-db/seen.json"),
        "v6-master-scores.csv": sha("/workspace/appsumo/reports/v6-master-scores.csv"),
        "closest_to_buy.csv": sha("/workspace/appsumo/deal-db/backtest-2026-10-29/closest_to_buy.csv"),
        "v7-master-scores.csv": sha("/workspace/appsumo/reports/v7-master-scores.csv"),
        "v8-master-scores.csv": sha("/workspace/appsumo/reports/v8-master-scores.csv"),
        "scores.json": sha("/workspace/appsumo/deal-db/scores.json"),
        "INDEX.md": sha(run / "new" / "INDEX.md"),
    },
    "notifiers_invoked": False,
    "gate_loop_invoked": False,
    "ncb_written": False,
}
run.joinpath("manifest.json").write_text(json.dumps(man, indent=2) + "\n")
print(json.dumps({k: man[k] for k in ("mode","run_id","run_date_et","prefilter_rc","compare_rc")}, indent=2))
PY

# Persist working state back into the data tree (not pushed unless COMMIT_DATA=true in the workflow)
rsync -a --delete \
  --exclude 'v6/' \
  --exclude 'v7/' \
  --exclude 'v8/' \
  --exclude 'deal-db/*.py' \
  --exclude 'deal-db/backtest-2026-10-29/*.py' \
  --exclude '__pycache__/' \
  --exclude 'deal-db/new/*/*.json' \
  --exclude 'deal-db/new/*/*.md' \
  /workspace/appsumo/ "${DATA_DIR}/appsumo/"
# Keep today's shadow INDEX + any flagged briefs (public deal facts, no secrets). Cap later if needed.
if [[ -d "/workspace/appsumo/deal-db/new/${RUN_DATE}" ]]; then
  mkdir -p "${DATA_DIR}/appsumo/deal-db/new/${RUN_DATE}"
  rsync -a "/workspace/appsumo/deal-db/new/${RUN_DATE}/" "${DATA_DIR}/appsumo/deal-db/new/${RUN_DATE}/"
fi

# Also copy compare + manifest into shadow/latest
V7_STATUS_RC="$(cat "$RUN_DIR/score_v7.rc" 2>/dev/null || echo 1)"
mkdir -p "${DATA_DIR}/shadow"
cp -a "$COMPARE_JSON" "${DATA_DIR}/shadow/latest-compare.json"
cp -a "$RUN_DIR/manifest.json" "${DATA_DIR}/shadow/latest-manifest.json"
python3 - << PY
import json, datetime, pathlib
p = pathlib.Path("$DATA_DIR/shadow/STATUS.json")
cmp = json.loads(pathlib.Path("$COMPARE_JSON").read_text()) if pathlib.Path("$COMPARE_JSON").exists() else {}
status = {
    "enabled": True,
    "mode": "shadow",
    "updated_et": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S ET"),
    "last_run_id": "$RUN_ID",
    "last_run_date_et": "$RUN_DATE",
    "last_ok": bool(cmp.get("ok")) and ($PRE_RC == 0) and ($V7_STATUS_RC == 0),
    "compare_ok": bool(cmp.get("ok")),
    "prefilter_rc": $PRE_RC,
    "score_v7_rc": $V7_STATUS_RC,
    "score_v8_rc": int(pathlib.Path("$RUN_DIR/score_v8.rc").read_text().strip() or 1) if pathlib.Path("$RUN_DIR/score_v8.rc").exists() else None,
    "shadow_scorers": ["$V8_MODEL"],
    "primary_scorer": "v7",
    "go_live": "needs 3 clean shadow days plus CTO diff review; alerts stay off (t701u)",
    "ncb": "not used in v1; data branch is the state store (NCB tables need the dashboard UI)",
}
p.write_text(json.dumps(status, indent=2) + "\n")
PY

echo "RUN_DIR=$RUN_DIR"
echo "PRE_RC=$PRE_RC CMP_RC=$CMP_RC"
# Fail the job on hard compare fail or prefilter fail. Warnings alone do not fail.
V7_RC="$(cat "$RUN_DIR/score_v7.rc" 2>/dev/null || echo 1)"
echo "PRE_RC=$PRE_RC V7_RC=$V7_RC CMP_RC=$CMP_RC"
if [[ "$PRE_RC" -ne 0 || "$V7_RC" -ne 0 || "$CMP_RC" -ne 0 ]]; then
  exit 1
fi
exit 0
