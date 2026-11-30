#!/usr/bin/env python3
"""Run vendored score_v7.py against the layout at /workspace/appsumo.

Writes reports/v7-master-scores.csv only (no live-box paths, no SUMMARY overwrite
unless --summary is set). Sets TODAY to the run date so budget_fit refund-by
dates follow the run; verdicts do not depend on TODAY.
No network, no AI, no notifiers.
"""
from __future__ import annotations

import argparse, collections as C, datetime as dt, os, sys
from pathlib import Path

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--appsumo-root", default="/workspace/appsumo")
    ap.add_argument("--scripts", default="", help="repo scripts/appsumo dir (v6 + v7 + deal-db)")
    ap.add_argument("--out", required=True)
    ap.add_argument("--summary", default="")
    ap.add_argument("--date", default="")
    a = ap.parse_args()

    root = Path(a.appsumo_root)
    scripts = Path(a.scripts) if a.scripts else Path(__file__).resolve().parents[1] / "scripts" / "appsumo"
    # Prefer vendored scripts on PYTHONPATH, with the layout shim for hardcoded A=/workspace/appsumo
    sys.path.insert(0, str(scripts / "v7"))
    sys.path.insert(0, str(scripts / "v6"))
    sys.path.insert(0, str(scripts / "deal-db"))
    sys.path.insert(0, str(root / "deal-db"))
    sys.path.insert(0, str(root / "v6"))
    sys.argv[:] = ["score_v7.py"]

    import score_v7 as V
    V.A = str(root)
    # common.A already imported inside V; also patch common if bound
    import common as Cmn
    Cmn.A = str(root)
    Cmn.DB = str(root / "deal-db")
    Cmn.MASTER = str(root / "reports" / "v6-master-scores.csv")
    V.OUT = a.out
    V.SUMMARY = a.summary or str(Path(a.out).with_suffix(".SUMMARY.md"))
    if a.date:
        V.TODAY = dt.date.fromisoformat(a.date)
    Path(V.OUT).parent.mkdir(parents=True, exist_ok=True)
    missing = [str(x) for x in (
        root / "reports" / "v6-master-scores.csv",
        root / "deal-db" / "seen.json",
        root / "deal-db" / "full-reassess" / "reassess_ALL.csv",
    ) if not x.exists()]
    if missing:
        print("run_v7 preflight missing:", *missing, sep="\n  ", file=sys.stderr)
        return 2
    # score_v7.main always writes OUT; it does not write SUMMARY (make_summary does).
    rows, M, D = V.main()
    cnt = C.Counter(z["v"] for z in rows)
    print("V7", dict(cnt), "n", len(rows), "master", len(M), "wrote", V.OUT)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
