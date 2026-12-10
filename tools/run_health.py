#!/usr/bin/env python3
"""run_health.py - deterministic stalled-daily-run detector. Stdlib only, zero AI/LLM calls.

Answers: "when did appsumo-prefilter-shadow last succeed, and if it has not, why?"
Distinguishes the GitHub billing block ("job was not started because ... payments have failed or
your spending limit needs to be increased") from a real pipeline failure, because the billing
block fails every job in ~2 s with zero steps and leaves NO row in NCB (so the dashboard Runs view
just looks empty). Reads only GitHub Actions metadata. Never prints a token.

Usage: GH_TOKEN=... python3 tools/run_health.py [--repo xilb51x/appsumo-watch] [--max-age-hours 30]
Exit: 0 healthy, 1 stale/failing (reason printed), 2 could not query GitHub.
"""
import argparse, json, os, sys, urllib.request, urllib.error
from datetime import datetime, timezone, timedelta

WORKFLOW = "appsumo-prefilter-shadow.yml"
BILLING_MARK = "recent account payments have failed or your spending limit needs to be increased"


def api(path, token):
    req = urllib.request.Request("https://api.github.com" + path, headers={
        "Accept": "application/vnd.github+json", "Authorization": "Bearer " + token,
        "X-GitHub-Api-Version": "2022-11-28", "User-Agent": "appsumo-watch-run-health"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def parse(ts):
    return datetime.fromisoformat(ts.replace("Z", "+00:00"))


def classify(runs, annotations_for, now, max_age_hours=30):
    """Pure function (unit-tested). runs: workflow_runs newest-first. annotations_for(run)->list[str]."""
    done = [r for r in runs if r.get("status") == "completed"]
    ok = [r for r in done if r.get("conclusion") == "success"]
    last_ok = parse(ok[0]["updated_at"]) if ok else None
    age = (now - last_ok) if last_ok else None
    if age is not None and age <= timedelta(hours=max_age_hours):
        return {"state": "healthy", "last_success": last_ok.isoformat(), "reason": "last success %.1f h ago" % (age.total_seconds() / 3600)}
    newest_fail = next((r for r in done if r.get("conclusion") == "failure"), None)
    reason = "no successful run in the window"
    cause = "unknown-failure"
    if newest_fail is not None:
        notes = annotations_for(newest_fail)
        if any(BILLING_MARK in n for n in notes):
            cause = "github-billing"
            reason = "GitHub did not start the job: payments failed or spending limit too low (account billing, not the pipeline, not AI)"
        else:
            cause = "pipeline-failure"
            reason = "latest run %s failed inside the job; read its log" % newest_fail.get("id")
    elif not done:
        cause = "no-runs"
        reason = "no completed runs; schedule/dispatch is not firing"
    return {"state": "stale", "cause": cause, "last_success": last_ok.isoformat() if last_ok else None, "reason": reason,
            "latest_failed_run": newest_fail.get("id") if newest_fail else None}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default="xilb51x/appsumo-watch")
    ap.add_argument("--max-age-hours", type=float, default=30)
    a = ap.parse_args()
    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    if not token:
        print("run_health: set GH_TOKEN or GITHUB_TOKEN", file=sys.stderr)
        return 2
    try:
        runs = api("/repos/%s/actions/workflows/%s/runs?per_page=30" % (a.repo, WORKFLOW), token)["workflow_runs"]

        def annotations_for(run):
            jobs = api("/repos/%s/actions/runs/%s/jobs" % (a.repo, run["id"]), token)["jobs"]
            out = []
            for j in jobs[:2]:
                try:
                    out += [x.get("message", "") for x in api("/repos/%s/check-runs/%s/annotations" % (a.repo, j["id"]), token)]
                except urllib.error.HTTPError:
                    pass
            return out
        res = classify(runs, annotations_for, datetime.now(timezone.utc), a.max_age_hours)
    except (urllib.error.URLError, KeyError) as e:
        print("run_health: GitHub query failed: %s" % type(e).__name__, file=sys.stderr)
        return 2
    print(json.dumps(res, indent=2))
    return 0 if res["state"] == "healthy" else 1


if __name__ == "__main__":
    sys.exit(main())
