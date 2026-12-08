#!/usr/bin/env python3
"""Stubbed Actions API tests for tools/idempotency_guard.py.

Required cases: already succeeded today → skip, none → run, API error → run,
manual force → run. Also covers midnight ET (not UTC), kill-switch no-ops,
and the workflow needs/if wiring.
"""
from __future__ import annotations

import json
import os
import stat
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))

import idempotency_guard as guard  # noqa: E402

PIN = "551f6fc83ea457d62a0d98237cbad105af8d557003051f41f3e7ca7b3f2470eb"
NOW_DEC8 = datetime(2026, 12, 8, 15, 0, tzinfo=timezone.utc)  # 10:00 AM EST


def _run(started: str, run_id: int = 10, conclusion: str = "success") -> dict:
    return {
        "id": run_id,
        "conclusion": conclusion,
        "run_started_at": started,
        "created_at": started,
    }


def _jobs(*rows: tuple[str, str]) -> list[dict]:
    return [{"name": name, "conclusion": conclusion} for name, conclusion in rows]


def _decide(
    runs: list[dict],
    jobs: dict[str, list | None],
    *,
    event: str = "schedule",
    bypass: str = "",
    now: datetime = NOW_DEC8,
    current_run_id: str = "999",
    work_jobs: tuple[str, ...] = ("shadow",),
    jobs_error: set[str] | None = None,
) -> guard.Decision:
    errors = jobs_error or set()

    def jobs_for(run_id: str) -> tuple[list | None, str | None]:
        if run_id in errors:
            return None, "stub jobs error"
        if run_id not in jobs:
            return None, "missing stub"
        return jobs[run_id], None

    return guard.decide(
        event=event,
        bypass=bypass,
        now=now,
        current_run_id=current_run_id,
        work_jobs=work_jobs,
        runs=runs,
        jobs_for=jobs_for,
    )


class DecisionTests(unittest.TestCase):
    def test_already_succeeded_today_skips(self) -> None:
        decision = _decide(
            [_run("2026-12-08T11:30:00Z", 41)],
            {"41": _jobs(("guard", "success"), ("shadow", "success"))},
        )
        self.assertTrue(decision.skip)
        self.assertIn("run 41", decision.reason)
        self.assertIn("shadow", decision.reason)

    def test_no_runs_does_not_skip(self) -> None:
        decision = _decide([], {})
        self.assertFalse(decision.skip)
        self.assertIn("no successful run", decision.reason)

    def test_total_count_without_runs_does_not_skip(self) -> None:
        # A broken created-filter has returned the unfiltered total_count
        # with an empty or stale workflow_runs array. Never trust the count.
        payload = {"total_count": 400, "workflow_runs": []}
        self.assertEqual(guard.extract_runs(payload), [])
        stale = {
            "total_count": 400,
            "workflow_runs": [_run("2026-12-07T11:30:00Z", 7)],
        }
        decision = _decide(
            guard.extract_runs(stale),
            {"7": _jobs(("shadow", "success"))},
        )
        self.assertFalse(decision.skip)

    def test_yesterday_evening_utc_is_not_today_et(self) -> None:
        # 2026-12-08T03:00:00Z is 10:00 PM EST on Dec 7. `date -u` would treat
        # midnight as 00:00Z and count this run as "today".
        decision = _decide(
            [_run("2026-12-08T03:00:00Z", 8)],
            {"8": _jobs(("shadow", "success"))},
        )
        self.assertFalse(decision.skip)

    def test_midnight_et_boundary_winter_and_summer(self) -> None:
        just_before = _decide(
            [_run("2026-12-08T04:59:59Z", 1)],
            {"1": _jobs(("shadow", "success"))},
        )
        at_midnight = _decide(
            [_run("2026-12-08T05:00:00Z", 2)],
            {"2": _jobs(("shadow", "success"))},
        )
        self.assertFalse(just_before.skip)
        self.assertTrue(at_midnight.skip)

        july_now = datetime(2026, 7, 8, 5, 0, tzinfo=timezone.utc)  # 1:00 AM EDT
        july_before = _decide(
            [_run("2026-07-08T03:30:00Z", 3)],
            {"3": _jobs(("shadow", "success"))},
            now=july_now,
        )
        july_after = _decide(
            [_run("2026-07-08T04:00:00Z", 4)],
            {"4": _jobs(("shadow", "success"))},
            now=july_now,
        )
        self.assertFalse(july_before.skip)
        self.assertTrue(july_after.skip)
        self.assertEqual(
            guard.et_midnight_utc(july_now).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "2026-07-08T04:00:00Z",
        )
        self.assertEqual(
            guard.et_midnight_utc(NOW_DEC8).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "2026-12-08T05:00:00Z",
        )

    def test_dst_spring_forward_and_fall_back(self) -> None:
        # 2026-03-08 07:00 UTC is 3:00 AM EDT, after the 2:00 AM jump.
        # Midnight that ET date is still 05:00 UTC (EST).
        spring_now = datetime(2026, 3, 8, 7, 0, tzinfo=timezone.utc)
        self.assertEqual(
            guard.et_midnight_utc(spring_now).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "2026-03-08T05:00:00Z",
        )
        before_jump_day = _decide(
            [_run("2026-03-08T04:30:00Z", 1)],
            {"1": _jobs(("shadow", "success"))},
            now=spring_now,
        )
        after_midnight = _decide(
            [_run("2026-03-08T05:30:00Z", 2)],
            {"2": _jobs(("shadow", "success"))},
            now=spring_now,
        )
        self.assertFalse(before_jump_day.skip)
        self.assertTrue(after_midnight.skip)

        # 2026-11-01 08:00 UTC is 3:00 AM EST, after the fallback.
        # Midnight that ET date was 04:00 UTC (EDT).
        fall_now = datetime(2026, 11, 1, 8, 0, tzinfo=timezone.utc)
        self.assertEqual(
            guard.et_midnight_utc(fall_now).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "2026-11-01T04:00:00Z",
        )

    def test_kill_switch_noop_does_not_count(self) -> None:
        decision = _decide(
            [_run("2026-12-08T11:30:00Z", 50)],
            {"50": _jobs(("guard", "skipped"), ("shadow", "skipped"))},
        )
        self.assertFalse(decision.skip)

    def test_guard_only_skip_does_not_count_but_earlier_work_does(self) -> None:
        only_guard = _decide(
            [_run("2026-12-08T12:00:00Z", 60)],
            {"60": _jobs(("guard", "success"), ("shadow", "skipped"))},
        )
        self.assertFalse(only_guard.skip)
        both = _decide(
            [
                _run("2026-12-08T12:00:00Z", 60),
                _run("2026-12-08T11:30:00Z", 59),
            ],
            {
                "60": _jobs(("guard", "success"), ("shadow", "skipped")),
                "59": _jobs(("guard", "success"), ("shadow", "success")),
            },
        )
        self.assertTrue(both.skip)
        self.assertIn("run 59", both.reason)

    def test_current_run_is_ignored(self) -> None:
        decision = _decide(
            [_run("2026-12-08T11:30:00Z", 77)],
            {"77": _jobs(("shadow", "success"))},
            current_run_id="77",
        )
        self.assertFalse(decision.skip)

    def test_failed_run_does_not_count(self) -> None:
        decision = _decide(
            [_run("2026-12-08T11:30:00Z", 12, conclusion="failure")],
            {"12": _jobs(("shadow", "success"))},
        )
        self.assertFalse(decision.skip)

    def test_verify_publish_counts_shards_do_not(self) -> None:
        shards_only = _decide(
            [_run("2026-12-08T06:17:00Z", 3)],
            {"3": _jobs(("guard", "success"), ("verify (0)", "success"), ("verify (1)", "success"))},
            work_jobs=("publish",),
        )
        self.assertFalse(shards_only.skip)
        published = _decide(
            [_run("2026-12-08T06:17:00Z", 4)],
            {
                "4": [
                    {"name": "verify (0)", "conclusion": "success"},
                    {
                        "name": "publish",
                        "conclusion": "success",
                        "steps": [
                            {"name": "Merge shard caches", "conclusion": "success"},
                            {"name": "Commit and push appsumo-data", "conclusion": "success"},
                        ],
                    },
                ]
            },
            work_jobs=("publish",),
        )
        self.assertTrue(published.skip)
        self.assertIn("publish", published.reason)
        dry = _decide(
            [_run("2026-12-08T06:17:00Z", 5)],
            {
                "5": [
                    {"name": "verify (0)", "conclusion": "success"},
                    {
                        "name": "publish",
                        "conclusion": "success",
                        "steps": [
                            {"name": "Commit and push appsumo-data", "conclusion": "skipped"},
                        ],
                    },
                ]
            },
            work_jobs=("publish",),
        )
        self.assertFalse(dry.skip)

    def test_dry_run_skipped_commit_does_not_consume_the_day(self) -> None:
        shadow = {
            "name": "shadow",
            "conclusion": "success",
            "steps": [
                {"name": "Run shadow prefilter", "conclusion": "success"},
                {"name": "Commit and push appsumo-data (success only)", "conclusion": "skipped"},
            ],
        }
        decision = _decide(
            [_run("2026-12-08T11:30:00Z", 15)],
            {"15": [shadow]},
        )
        self.assertFalse(decision.skip)
        pushed = {
            "name": "shadow",
            "conclusion": "success",
            "steps": [
                {"name": "Commit and push appsumo-data (success only)", "conclusion": "success"},
            ],
        }
        again = _decide(
            [_run("2026-12-08T11:30:00Z", 16)],
            {"16": [pushed]},
        )
        self.assertTrue(again.skip)

    def test_jobs_lookup_error_fails_open(self) -> None:
        decision = _decide(
            [_run("2026-12-08T11:30:00Z", 41)],
            {},
            jobs_error={"41"},
        )
        self.assertFalse(decision.skip)
        self.assertIn("fail open", decision.reason)

    def test_force_bypass_on_dispatch_only(self) -> None:
        runs = [_run("2026-12-08T11:30:00Z", 41)]
        jobs = {"41": _jobs(("shadow", "success"))}
        forced = _decide(runs, jobs, event="workflow_dispatch", bypass="force")
        dated = _decide(runs, jobs, event="workflow_dispatch", bypass="2026-12-01")
        dry = _decide(runs, jobs, event="workflow_dispatch", bypass="dry")
        scheduled = _decide(runs, jobs, event="schedule", bypass="force")
        plain = _decide(runs, jobs, event="workflow_dispatch", bypass="")
        self.assertFalse(forced.skip)
        self.assertFalse(dated.skip)
        self.assertFalse(dry.skip)
        self.assertTrue(scheduled.skip)
        self.assertTrue(plain.skip)
        self.assertEqual(forced.reason, "manual bypass")


class CliTests(unittest.TestCase):
    def _fake_gh(self, root: Path) -> None:
        script = root / "gh"
        script.write_text(
            """#!/bin/sh
printf '%s\\n' "$*" >> "${FAKE_GH_LOG:?}"
if [ "${FAKE_GH_MODE:-ok}" = error ]; then
  echo "stub api error" >&2
  exit 1
fi
for arg in "$@"; do
  case "$arg" in
    */jobs|*/jobs/*)
      cat "${FAKE_GH_JOBS:?}"
      exit 0
      ;;
  esac
done
cat "${FAKE_GH_RUNS:?}"
exit 0
"""
        )
        script.chmod(script.stat().st_mode | stat.S_IEXEC)

    def _run_cli(self, *, mode: str, event: str, bypass: str, runs: dict, jobs: dict) -> tuple[str, str]:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._fake_gh(root)
            runs_path = root / "runs.json"
            jobs_path = root / "jobs.json"
            log_path = root / "gh.log"
            out_path = root / "github_output"
            runs_path.write_text(json.dumps(runs))
            jobs_path.write_text(json.dumps(jobs))
            env = {
                # gh is the stub; cat/printf still come from the real PATH.
                "PATH": f"{root}:/usr/bin:/bin",
                "FAKE_GH_MODE": mode,
                "FAKE_GH_RUNS": str(runs_path),
                "FAKE_GH_JOBS": str(jobs_path),
                "FAKE_GH_LOG": str(log_path),
                "GUARD_EVENT": event,
                "GUARD_BYPASS": bypass,
                "GUARD_WORKFLOW": "appsumo-prefilter-shadow.yml",
                "GUARD_WORK_JOBS": "shadow",
                "GUARD_RUN_ID": "999",
                "GUARD_REPOSITORY": "xilb51x/appsumo-watch",
                "GUARD_NOW": "2026-12-08T15:00:00Z",
                "GITHUB_OUTPUT": str(out_path),
            }
            proc = subprocess.run(
                [sys.executable, str(ROOT / "tools" / "idempotency_guard.py")],
                check=False,
                capture_output=True,
                text=True,
                env=env,
            )
            self.assertEqual(proc.returncode, 0, proc.stderr)
            output = out_path.read_text() if out_path.exists() else ""
            log = log_path.read_text() if log_path.exists() else ""
            self.assertEqual(proc.stdout.splitlines()[0], output.strip())
            return output.strip(), log

    def test_cli_already_succeeded_today_skips(self) -> None:
        line, log = self._run_cli(
            mode="ok",
            event="schedule",
            bypass="",
            runs={
                "total_count": 99,
                "workflow_runs": [_run("2026-12-08T11:30:00Z", 41)],
            },
            jobs={"jobs": _jobs(("guard", "success"), ("shadow", "success"))},
        )
        self.assertEqual(line, "skip=true")
        self.assertIn("/runs", log)
        self.assertIn("/jobs", log)

    def test_cli_none_runs(self) -> None:
        line, log = self._run_cli(
            mode="ok",
            event="schedule",
            bypass="",
            runs={"total_count": 0, "workflow_runs": []},
            jobs={"jobs": []},
        )
        self.assertEqual(line, "skip=false")
        self.assertNotIn("/jobs", log)

    def test_cli_api_error_runs(self) -> None:
        line, log = self._run_cli(
            mode="error",
            event="schedule",
            bypass="",
            runs={
                "total_count": 1,
                "workflow_runs": [_run("2026-12-08T11:30:00Z", 41)],
            },
            jobs={"jobs": _jobs(("shadow", "success"))},
        )
        self.assertEqual(line, "skip=false")
        self.assertIn("/runs", log)
        self.assertNotIn("/jobs", log)

    def test_cli_force_runs_without_calling_api(self) -> None:
        line, log = self._run_cli(
            mode="ok",
            event="workflow_dispatch",
            bypass="force",
            runs={
                "total_count": 1,
                "workflow_runs": [_run("2026-12-08T11:30:00Z", 41)],
            },
            jobs={"jobs": _jobs(("shadow", "success"))},
        )
        self.assertEqual(line, "skip=false")
        self.assertEqual(log, "")


def _load_workflow(path: Path) -> dict:
    loader_cls = type("WorkflowLoader", (yaml.SafeLoader,), {})
    resolvers: dict = {}
    for key, vals in yaml.SafeLoader.yaml_implicit_resolvers.items():
        resolvers[key] = [item for item in vals if item[0] != "tag:yaml.org,2002:bool"]
    loader_cls.yaml_implicit_resolvers = resolvers
    loaded = yaml.load(path.read_text(), Loader=loader_cls)
    if not isinstance(loaded, dict):
        raise AssertionError(f"{path} did not parse to a mapping")
    return loaded


class WorkflowTests(unittest.TestCase):
    def test_no_new_workflow_files(self) -> None:
        names = {path.name for path in (ROOT / ".github" / "workflows").glob("*.yml")}
        self.assertEqual(
            names,
            {
                "appsumo-prefilter-shadow.yml",
                "dashboard-ci.yml",
                "investigate.yml",
                "tests.yml",
                "verify-api.yml",
            },
        )

    def test_gitleaks_pin_matches_every_download(self) -> None:
        for name in ("appsumo-prefilter-shadow.yml", "dashboard-ci.yml", "verify-api.yml"):
            text = (ROOT / ".github" / "workflows" / name).read_text()
            downloads = text.count("gitleaks_8.30.1_linux_x64.tar.gz")
            self.assertGreater(downloads, 0, name)
            self.assertEqual(text.count(PIN), downloads, name)
            self.assertEqual(text.count(f"{PIN}  /tmp/gitleaks.tgz"), downloads, name)
            self.assertEqual(text.count("sha256sum -c -"), downloads, name)

    def test_prefilter_wiring(self) -> None:
        doc = _load_workflow(ROOT / ".github" / "workflows" / "appsumo-prefilter-shadow.yml")
        jobs = doc["jobs"]
        self.assertEqual(set(jobs), {"guard", "shadow"})
        guard_job = jobs["guard"]
        self.assertEqual(guard_job["permissions"], {"actions": "read", "contents": "read"})
        self.assertIn("APPSUMO_PREFILTER_SHADOW != 'false'", guard_job["if"])
        shadow = jobs["shadow"]
        self.assertEqual(shadow["needs"], "guard")
        self.assertIn("needs.guard.outputs.skip != 'true'", shadow["if"])
        self.assertIn("!cancelled()", shadow["if"])
        self.assertIn("APPSUMO_PREFILTER_SHADOW != 'false'", shadow["if"])
        self.assertIn("idempotency_guard.py", guard_job["steps"][1]["run"])
        self.assertEqual(guard_job["steps"][1]["env"]["GUARD_WORK_JOBS"], "shadow")
        inputs = doc["on"]["workflow_dispatch"]["inputs"]
        self.assertIn("force", inputs)
        self.assertEqual(doc["concurrency"]["cancel-in-progress"], "false")

    def test_verify_api_wiring(self) -> None:
        doc = _load_workflow(ROOT / ".github" / "workflows" / "verify-api.yml")
        jobs = doc["jobs"]
        self.assertEqual(set(jobs), {"guard", "verify", "publish"})
        guard_job = jobs["guard"]
        self.assertEqual(guard_job["permissions"], {"actions": "read", "contents": "read"})
        self.assertIn("APPSUMO_VERIFY_API != 'false'", guard_job["if"])
        verify = jobs["verify"]
        self.assertEqual(verify["needs"], "guard")
        self.assertIn("needs.guard.outputs.skip != 'true'", verify["if"])
        self.assertIn("!cancelled()", verify["if"])
        self.assertIn("APPSUMO_VERIFY_API != 'false'", verify["if"])
        publish = jobs["publish"]
        self.assertEqual(list(publish["needs"]), ["guard", "verify"])
        self.assertIn("needs.guard.outputs.skip != 'true'", publish["if"])
        self.assertIn("needs.verify.result != 'skipped'", publish["if"])
        self.assertIn("always()", publish["if"])
        self.assertIn("APPSUMO_VERIFY_API != 'false'", publish["if"])
        self.assertEqual(guard_job["steps"][1]["env"]["GUARD_WORK_JOBS"], "publish")
        self.assertEqual(doc["concurrency"]["group"], "verify-api")
        self.assertEqual(doc["concurrency"]["cancel-in-progress"], "false")
        # publish still shares the prefilter lock so a cache push and a score don't overlap
        self.assertEqual(publish["concurrency"]["group"], "appsumo-prefilter-shadow")


if __name__ == "__main__":
    unittest.main()
