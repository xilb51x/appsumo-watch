#!/usr/bin/env bash
# Offline tests for the curl wrapper. Does not talk to the network.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
export EGRESS_LOG="$TMP/egress.log"
export APPSUMO_REAL_CURL="$TMP/fake-curl"
export PATH="$TMP:$PATH"
# fake curl records args and exits 0
cat > "$TMP/fake-curl" << 'F'
#!/bin/sh
echo "FAKE_CURL $*" > "${FAKE_OUT:-/tmp/fake-curl.out}"
exit 0
F
chmod +x "$TMP/fake-curl"
export FAKE_OUT="$TMP/out.txt"

CURL="$ROOT/tools/bin/curl"
fail=0
assert_deny() {
  if "$CURL" "$@" >"$TMP/stdout" 2>"$TMP/stderr"; then
    echo "FAIL expected deny: $*" >&2; fail=1
  else
    echo "ok deny: $*"
  fi
}
assert_allow() {
  rm -f "$FAKE_OUT"
  if ! "$CURL" "$@" >"$TMP/stdout" 2>"$TMP/stderr"; then
    echo "FAIL expected allow: $*" >&2; cat "$TMP/stderr" >&2; fail=1
  else
    echo "ok allow: $*"
  fi
}

assert_allow -s -L -A "Test" --compressed --max-time 40 -w '\n__HTTP__%{http_code}' \
  'https://appsumo.com/api/v2/deals/esbrowse/?sort=latest&per_page=50&page=1'
assert_allow 'https://www.appsumo.com/products/foo/'
assert_allow 'https://api.appsumo.com/v2/x'
assert_deny 'https://example.com/'
assert_deny 'http://appsumo.com/'
assert_deny -X POST 'https://appsumo.com/'
assert_deny --data 'a=b' 'https://appsumo.com/'
assert_deny -u 'user:pass' 'https://appsumo.com/'
assert_deny -H 'Authorization: Bearer abc' 'https://appsumo.com/'
assert_deny 'https://pushover.net/1/messages.json'

# PATH check style: wrapper should have logged ALLOW/DENY
grep -q 'ALLOW GET https://appsumo.com/api/v2/deals/esbrowse' "$EGRESS_LOG"
grep -q 'DENY host not allowed' "$EGRESS_LOG"
if [[ "$fail" -ne 0 ]]; then exit 1; fi
echo "test_curl_guard.sh PASS"
