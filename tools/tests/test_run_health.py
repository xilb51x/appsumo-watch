#!/usr/bin/env python3
"""Offline tests for tools/run_health.py classify(). No network."""
import os, sys
from datetime import datetime, timezone
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import run_health as rh

NOW = datetime(2026, 12, 10, 16, 0, tzinfo=timezone.utc)
def run(i, concl, upd): return {"id": i, "status": "completed", "conclusion": concl, "updated_at": upd}

# 1. recent success -> healthy
r = rh.classify([run(1, "success", "2026-12-10T11:31:00Z")], lambda x: [], NOW)
assert r["state"] == "healthy", r
# 2. Dec 7 success then billing-blocked failures -> stale, cause github-billing
runs = [run(3, "failure", "2026-12-10T11:30:32Z"), run(2, "failure", "2026-12-10T01:37:10Z"), run(1, "success", "2026-12-07T11:31:40Z")]
r = rh.classify(runs, lambda x: ["The job was not started because " + rh.BILLING_MARK + ". Please check"], NOW)
assert r["state"] == "stale" and r["cause"] == "github-billing" and r["latest_failed_run"] == 3, r
# 3. real failure with no billing annotation
r = rh.classify(runs, lambda x: [], NOW)
assert r["cause"] == "pipeline-failure", r
# 4. nothing at all
r = rh.classify([], lambda x: [], NOW)
assert r["cause"] == "no-runs", r
print("test_run_health OK")
