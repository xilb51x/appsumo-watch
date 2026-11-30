#!/usr/bin/env python3
"""Offline compare check against the frozen Nov 30 baseline + a synthetic 0-new INDEX."""
from __future__ import annotations

import csv, json, shutil, subprocess, sys, tempfile
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
# baseline lives in the data staging folder next to this repo during bootstrap;
# in CI the test is skipped unless --baseline is passed.
DEFAULT_BASE = Path("/workspace/appsumo-watch-data-staging/baseline/2026-11-30")

def main() -> int:
    base = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_BASE
    if not base.exists():
        print("SKIP no baseline at", base)
        return 0
    master = base / "v6-master-scores.csv"
    rows = list(csv.DictReader(master.open()))
    c = Counter(r["v6_verdict"] for r in rows)
    assert len(rows) == 1029, len(rows)
    assert c.get("Buy", 0) == 0 and c.get("Watch") == 32 and c.get("Skip") == 997, c

    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        appsumo = td / "appsumo"
        run = td / "run"
        (appsumo / "reports").mkdir(parents=True)
        (appsumo / "deal-db" / "new" / "2026-11-30").mkdir(parents=True)
        (appsumo / "deal-db" / "backtest-2026-10-29").mkdir(parents=True)
        shutil.copy(master, appsumo / "reports" / "v6-master-scores.csv")
        shutil.copy(base / "closest_to_buy.csv", appsumo / "deal-db" / "backtest-2026-10-29" / "closest_to_buy.csv")
        v7src = base / "v7-proposal-2026-11-30.csv"
        if not v7src.exists():
            v7src = base / "v7-master-scores.csv"
        if v7src.exists():
            shutil.copy(v7src, appsumo / "reports" / "v7-master-scores.csv")
        # scores.json hash: empty optional
        (appsumo / "deal-db" / "new" / "2026-11-30" / "INDEX.md").write_text(
            "# AppSumo new/changed deals - 2026-11-30\n\n"
            "Listing: 942 live deals (506 main + 542 Radar/labs); flagged 0; gone since last run 0; unreadable 0\n\n"
            "| Deal | Entry | Why | Pre-fill |\n|---|---|---|---|\n"
        )
        run.mkdir()
        (run / "date.txt").write_text("2026-11-30\n")
        (run / "prefilter.out").write_text("NO NEWS (2026-11-30: 0 changed-only, none needs judgment)\n")
        (run / "prefilter.rc").write_text("0\n")
        (run / "score_new_v6.out").write_text("NO NEW SCORES\n")
        (run / "egress.log").write_text(
            "ALLOW GET https://appsumo.com/api/v2/deals/esbrowse/?sort=latest&per_page=50&page=1\n"
            "ALLOW GET https://appsumo.com/api/v2/deals/esbrowse/?is_labs=true&type=lifetime-deal&sort=latest&per_page=50&page=1\n"
        )
        out = run / "compare.json"
        r = subprocess.run(
            [sys.executable, str(ROOT / "tools" / "compare_shadow.py"),
             "--baseline-dir", str(base),
             "--appsumo-root", str(appsumo),
             "--run-dir", str(run),
             "--expect-new", "0",
             "--out", str(out)],
            check=False, capture_output=True, text=True,
        )
        print(r.stdout)
        if r.returncode != 0:
            print(r.stderr)
            print("compare failed")
            return 1
        rep = json.loads(out.read_text())
        assert rep["ok"] is True, rep
        assert rep["shadow_index"]["new_deals"] == 0, rep["shadow_index"]
        assert rep["closest_to_buy"]["identical"] is True
        assert rep["master"]["master_shadow"]["n"] == 1029
        if (appsumo / "reports" / "v7-master-scores.csv").exists():
            assert rep["v7"]["n"] == 1029
            assert rep["v7"]["buy"] == 8 and rep["v7"]["watch"] == 398 and rep["v7"]["skip"] == 623
            assert "Watch->Buy" in (rep.get("v6_vs_v7") or {}).get("moves") or "Skip->Buy" in (rep.get("v6_vs_v7") or {}).get("moves", {})
        print("test_compare.py PASS")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
