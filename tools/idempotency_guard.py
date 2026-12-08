#!/usr/bin/env python3
"""Skip a scheduled workflow when its work already succeeded today (ET).

GitHub cron and the Cloudflare actions-dispatch hub can both start
appsumo-prefilter-shadow and verify-api. This guard fails open: any
checkout, token, or Actions API problem prints skip=false so the work runs.

Midnight is America/New_York, including EDT/EST. Do not compute it with
`TZ=America/New_York date -d 'YYYY-MM-DD 00:00' -u`: GNU date treats -u as
TZ=UTC for parsing, so that command is midnight UTC (verified 2026-12-08 →
2026-12-08T00:00:00Z, which is 7:00 PM the previous evening in EST).

A run counts only when a work job succeeded (shadow, or verify/publish).
Workflows whose jobs were skipped (kill switch, or an earlier guard skip)
are conclusion=success on GitHub and must not block a later real run.
The runs API `total_count` is not used: a wrong created-filter returns the
unfiltered total and would skip every future day.
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
from collections.abc import Callable
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

ET = ZoneInfo("America/New_York")


class Decision:
    def __init__(self, skip: bool, reason: str) -> None:
        self.skip = skip
        self.reason = reason


def parse_github_time(value: object) -> datetime | None:
    if not isinstance(value, str) or not value:
        return None
    text = value.replace("Z", "+00:00")
    try:
        parsed = datetime.fromisoformat(text)
    except ValueError:
        return None
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=timezone.utc)
    return parsed.astimezone(timezone.utc)


def et_midnight_utc(now: datetime) -> datetime:
    """Start of the current America/New_York calendar day, in UTC."""
    if now.tzinfo is None:
        now = now.replace(tzinfo=timezone.utc)
    local = now.astimezone(ET)
    midnight = local.replace(hour=0, minute=0, second=0, microsecond=0)
    return midnight.astimezone(timezone.utc)


def extract_runs(payload: object) -> list[dict]:
    if isinstance(payload, list):
        rows = payload
    elif isinstance(payload, dict) and isinstance(payload.get("workflow_runs"), list):
        rows = payload["workflow_runs"]
    else:
        return []
    return [row for row in rows if isinstance(row, dict)]


def run_started(run: dict) -> datetime | None:
    return parse_github_time(run.get("run_started_at")) or parse_github_time(run.get("created_at"))


def job_name_matches(name: str, prefix: str) -> bool:
    return name == prefix or name.startswith(prefix + " ") or name.startswith(prefix + "(")


def commit_step_was_skipped(job: dict) -> bool:
    """A commit_data=false dry run skips "Commit and push" but the job still succeeds.

    That must not consume today's slot, or the later real run would not push.
    Jobs with no step list (or no commit step) are judged on the job conclusion.
    """
    steps = job.get("steps")
    if not isinstance(steps, list):
        return False
    for step in steps:
        if not isinstance(step, dict):
            continue
        if "Commit and push" not in str(step.get("name") or ""):
            continue
        if str(step.get("conclusion") or "").lower() == "skipped":
            return True
    return False


def matching_work_job(jobs: list, prefixes: tuple[str, ...]) -> str | None:
    for job in jobs:
        if not isinstance(job, dict):
            continue
        if str(job.get("conclusion") or "").lower() != "success":
            continue
        name = str(job.get("name") or "")
        if not any(job_name_matches(name, prefix) for prefix in prefixes):
            continue
        if commit_step_was_skipped(job):
            continue
        return name
    return None


def decide(
    *,
    event: str,
    bypass: str,
    now: datetime,
    current_run_id: str,
    work_jobs: tuple[str, ...],
    runs: list[dict],
    jobs_for: Callable[[str], tuple[list | None, str | None]],
) -> Decision:
    """Return whether to skip. jobs_for(run_id) -> (jobs, error)."""
    if event == "workflow_dispatch" and bypass.strip():
        return Decision(False, "manual bypass")
    if not work_jobs:
        return Decision(False, "no work-job names configured; fail open")

    since = et_midnight_utc(now)
    since_iso = since.strftime("%Y-%m-%dT%H:%M:%SZ")
    candidates: list[tuple[datetime, dict]] = []
    current = str(current_run_id or "")
    for run in runs:
        if str(run.get("conclusion") or "").lower() != "success":
            continue
        run_id = run.get("id")
        if run_id is None:
            continue
        if current and str(run_id) == current:
            continue
        started = run_started(run)
        if started is None or started < since:
            continue
        candidates.append((started, run))
    candidates.sort(key=lambda item: item[0], reverse=True)
    if not candidates:
        return Decision(False, f"no successful run since {since_iso}")

    saw_error = False
    for _started, run in candidates:
        run_id = str(run.get("id"))
        jobs, err = jobs_for(run_id)
        if err or jobs is None:
            saw_error = True
            continue
        matched = matching_work_job(jobs, work_jobs)
        if matched:
            return Decision(
                True,
                f"already succeeded today (ET): run {run_id} job {matched} since {since_iso}",
            )
    if saw_error:
        return Decision(False, "could not read job conclusions; fail open")
    return Decision(False, f"no work-job success since {since_iso}")


def gh_json(args: list[str]) -> tuple[object | None, str | None]:
    try:
        proc = subprocess.run(
            ["gh", "api", *args],
            check=False,
            capture_output=True,
            text=True,
            timeout=25,
        )
    except (OSError, subprocess.TimeoutExpired) as exc:
        return None, str(exc)
    if proc.returncode != 0:
        detail = (proc.stderr or proc.stdout or "").strip().replace("\n", " ")
        return None, (detail[:300] or f"gh exit {proc.returncode}")
    try:
        return json.loads(proc.stdout), None
    except json.JSONDecodeError as exc:
        return None, f"invalid JSON from gh: {exc}"


def fetch_runs(repo: str, workflow: str) -> tuple[object | None, str | None]:
    # No `created` filter and no total_count: both have mis-counted this endpoint.
    # 30 newest successes is enough for a twice-a-day workflow.
    return gh_json(
        [
            "-X",
            "GET",
            f"repos/{repo}/actions/workflows/{workflow}/runs",
            "-f",
            "status=success",
            "-f",
            "per_page=30",
        ]
    )


def fetch_jobs(repo: str, run_id: str) -> tuple[list | None, str | None]:
    payload, err = gh_json(
        [
            "-X",
            "GET",
            f"repos/{repo}/actions/runs/{run_id}/jobs",
            "-f",
            "filter=latest",
            "-f",
            "per_page=100",
        ]
    )
    if err:
        return None, err
    if not isinstance(payload, dict) or not isinstance(payload.get("jobs"), list):
        return None, "jobs payload missing jobs array"
    return payload["jobs"], None


def run_from_env() -> Decision:
    event = os.environ.get("GUARD_EVENT", "")
    bypass = os.environ.get("GUARD_BYPASS", "")
    now_raw = os.environ.get("GUARD_NOW", "")
    now = parse_github_time(now_raw) if now_raw else datetime.now(timezone.utc)
    if now is None:
        return Decision(False, "bad GUARD_NOW; fail open")
    work_jobs = tuple(
        part.strip() for part in os.environ.get("GUARD_WORK_JOBS", "").split(",") if part.strip()
    )
    current = os.environ.get("GUARD_RUN_ID", "")

    if event == "workflow_dispatch" and bypass.strip():
        return Decision(False, "manual bypass")
    if not work_jobs:
        return Decision(False, "GUARD_WORK_JOBS unset; fail open")

    repo = os.environ.get("GUARD_REPOSITORY", "").strip()
    workflow = os.environ.get("GUARD_WORKFLOW", "").strip()
    if not repo or not workflow:
        return Decision(False, "repository or workflow unset; fail open")

    payload, err = fetch_runs(repo, workflow)
    if err:
        return Decision(False, f"Actions API error; fail open: {err}")
    runs = extract_runs(payload)

    def jobs_for(run_id: str) -> tuple[list | None, str | None]:
        return fetch_jobs(repo, run_id)

    return decide(
        event=event,
        bypass=bypass,
        now=now,
        current_run_id=current,
        work_jobs=work_jobs,
        runs=runs,
        jobs_for=jobs_for,
    )


def emit(decision: Decision) -> None:
    line = "skip=true" if decision.skip else "skip=false"
    print(line)
    print(decision.reason)
    path = os.environ.get("GITHUB_OUTPUT")
    if path:
        with open(path, "a", encoding="utf-8") as handle:
            handle.write(line + "\n")


def main() -> int:
    try:
        decision = run_from_env()
    except Exception as exc:
        decision = Decision(False, f"guard error; fail open: {exc}")
    emit(decision)
    return 0


if __name__ == "__main__":
    sys.exit(main())
