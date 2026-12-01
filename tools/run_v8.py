#!/usr/bin/env python3
"""Run vendored score_v8.py (v8.1, command-center 666b7ac) against the layout at /workspace/appsumo.

Shadow column only: writes reports/v8-master-scores.csv. v7 stays the NCB/parity scorer.
Slug list = reports/v7-master-scores.csv (same rows v7 scored); deal facts = deal-db raw/ + new/;
owned stack = capabilities.csv (36 inactive/expired rows excluded inside score_v8).
No network, no AI, no notifiers. The 23-deal cart backtest is skipped (box-only inputs).
"""
from __future__ import annotations
import argparse, collections as C, os, sys
from pathlib import Path

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--appsumo-root", default="/workspace/appsumo")
    ap.add_argument("--scripts", default="", help="repo scripts/appsumo dir")
    ap.add_argument("--out", required=True)
    ap.add_argument("--date", default="", help="ET run date YYYY-MM-DD (deadline/age math)")
    a = ap.parse_args()
    root = Path(a.appsumo_root)
    scripts = Path(a.scripts) if a.scripts else Path(__file__).resolve().parents[1] / "scripts" / "appsumo"
    missing = [str(x) for x in (root / "capabilities.csv", root / "reports" / "v7-master-scores.csv", root / "deal-db" / "raw") if not x.exists()]
    if missing:
        print("run_v8 preflight missing:", *missing, sep="\n  ", file=sys.stderr)
        return 2
    os.environ["APPSUMO_ROOT"] = str(root)
    os.environ["APPSUMO_V7_CSV"] = str(root / "reports" / "v7-master-scores.csv")
    os.environ["APPSUMO_V8_CATALOG_OUT"] = a.out
    os.environ["APPSUMO_V8_OUT"] = str(Path(a.out).parent)
    if a.date:
        os.environ["APPSUMO_V8_DATE"] = a.date
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    sys.path.insert(0, str(scripts / "v8"))
    import score_v8 as S
    _cart, cat, _owned, dropped, _v7 = S.main(run_cart=False)
    cnt = C.Counter(z["v"] for z in cat)
    rt = C.Counter(z["runtime_model"] for z in cat)
    print("V8", dict(cnt), "n", len(cat), "inactive_owned_excluded", len(dropped), "runtime", dict(rt), "wrote", a.out)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
