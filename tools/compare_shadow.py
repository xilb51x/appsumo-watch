#!/usr/bin/env python3
"""Compare a shadow prefilter run to the boxed catch-up baseline (and optional later box runs).

Exit 0: hard checks passed (warnings allowed, e.g. catalog drift after the seed).
Exit 1: hard failure (missing outputs, scores.json mutated, review failed, egress deny).
Does not print secrets. Box runs stay manual; pass --box-summary / --box-master when you have one.
"""
from __future__ import annotations

import argparse, csv, hashlib, json, os, re, sys
from collections import Counter
from pathlib import Path

LISTING_RE = re.compile(
    r"Listing:\s*(\d+)\s*live deals\s*\((\d+)\s*main\s*\+\s*(\d+)\s*Radar",
    re.I,
)
FLAGGED_RE = re.compile(r"flagged\s+(\d+)", re.I)
GONE_RE = re.compile(r"gone[^\n]*?\s(\d+)", re.I)
UNREAD_RE = re.compile(r"unreadable\s+(\d+)", re.I)
REVIEW_OUT_RE = re.compile(
    r"listing\s+(\d+)\s*\((\d+)\s*main\s*\+\s*(\d+)\s*radar.*?\)\s*\|\s*flagged\s+(\d+)\s*\|\s*gone\s+(\d+)\s*\|\s*unreadable\s+(\d+)",
    re.I,
)
NEW_ROW_RE = re.compile(r"NEW deal", re.I)
MASTER_EXPECT = re.compile(
    r"(\d+)\s+scored rows:\s*\*\*(\d+)\s*Buy\s*/\s*(\d+)\s*Watch\s*/\s*(\d+)\s*Skip\*\*",
    re.I,
)
NEW_TOTAL_RE = re.compile(r"\*\*Total new\*\*\s*\|\s*\*\*(\d+)\*\*", re.I)

def sha256(p: Path) -> str | None:
    if not p.exists():
        return None
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()

def verdicts(path: Path) -> dict:
    if not path.exists():
        return {"exists": False, "n": 0, "counts": {}}
    rows = list(csv.DictReader(path.open(newline="", encoding="utf-8", errors="replace")))
    c = Counter((r.get("v6_verdict") or "").strip() or "(empty)" for r in rows)
    return {"exists": True, "n": len(rows), "counts": dict(c), "buy": c.get("Buy", 0),
            "watch": c.get("Watch", 0), "skip": c.get("Skip", 0)}

def parse_index(path: Path) -> dict:
    out = {"exists": path.exists(), "listing": None, "main": None, "radar": None,
           "flagged": None, "gone": None, "unreadable": None, "new_deals": 0, "changed": 0}
    if not path.exists():
        return out
    txt = path.read_text(encoding="utf-8", errors="replace")
    m = LISTING_RE.search(txt)
    if m:
        out["listing"], out["main"], out["radar"] = map(int, m.groups())
    m = FLAGGED_RE.search(txt)
    if m: out["flagged"] = int(m.group(1))
    # "gone since last run N"
    m = re.search(r"gone since last run\s+(\d+)", txt, re.I)
    if m: out["gone"] = int(m.group(1))
    m = UNREAD_RE.search(txt)
    if m: out["unreadable"] = int(m.group(1))
    new = ch = 0
    for ln in txt.splitlines():
        if not ln.startswith("|"):
            continue
        if "NEW deal" in ln:
            new += 1
        elif re.search(r"price |Plus price |tiers |rating |reviews |ENDING SOON|end date ", ln):
            ch += 1
    out["new_deals"] = new
    out["changed"] = ch
    return out

def parse_review_stdout(text: str) -> dict:
    m = REVIEW_OUT_RE.search(text or "")
    if not m:
        return {}
    keys = ("listing", "main", "radar", "flagged", "gone", "unreadable")
    return dict(zip(keys, map(int, m.groups())))

def parse_baseline_summary(path: Path) -> dict:
    out = {"exists": path.exists()}
    if not path.exists():
        return out
    txt = path.read_text(encoding="utf-8", errors="replace")
    m = MASTER_EXPECT.search(txt)
    if m:
        out["master_n"], out["buy"], out["watch"], out["skip"] = map(int, m.groups())
    m = NEW_TOTAL_RE.search(txt)
    if m:
        out["box_new_total"] = int(m.group(1))
    m = re.search(r"Live now:\s*\*\*(\d+)\*\*\s*deals\s*\((\d+)\s*main\s*\+\s*(\d+)\s*Radar", txt)
    if m:
        out["listing"], out["main"], out["radar"] = map(int, m.groups())
    m = re.search(r"Gone from listing[^\n]*\*\*(\d+)\*\*", txt)
    if m:
        out["gone"] = int(m.group(1))
    m = re.search(r"Unreadable:\s*\*\*(\d+)\*\*", txt)
    if m:
        out["unreadable"] = int(m.group(1))
    m = re.search(r"Flagged\s+(\d+)\s*\((\d+)\s*NEW", txt)
    if m:
        out["flagged"] = int(m.group(1))
        out["box_new_total"] = out.get("box_new_total", int(m.group(2)))
    return out

def read(p: Path) -> str:
    return p.read_text(encoding="utf-8", errors="replace") if p.exists() else ""

def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--baseline-dir", required=True, help="Frozen box catch-up dir (SUMMARY.md, master CSV, closest CSV)")
    ap.add_argument("--appsumo-root", required=True, help="Shadow working tree (/workspace/appsumo in the runner)")
    ap.add_argument("--run-dir", required=True, help="This run's output dir (prefilter.out, review.out, egress.log, manifest)")
    ap.add_argument("--expect-new", type=int, default=0, help="Expected NEW deal count (0 after today's catch-up)")
    ap.add_argument("--out", required=True, help="Write compare JSON here")
    a = ap.parse_args()

    base = Path(a.baseline_dir)
    root = Path(a.appsumo_root)
    run = Path(a.run_dir)
    warnings, hard, notes = [], [], []

    summary = parse_baseline_summary(base / "SUMMARY.md")
    box_master = verdicts(base / "v6-master-scores.csv")
    sh_master = verdicts(root / "reports" / "v6-master-scores.csv")
    idx = parse_index(root / "deal-db" / "new" / _newest_date(root / "deal-db" / "new") / "INDEX.md") if (root / "deal-db" / "new").is_dir() else parse_index(Path("/dev/null"))
    # prefer date from manifest / prefilter
    date = _run_date(run, root)
    if date:
        idx = parse_index(root / "deal-db" / "new" / date / "INDEX.md")

    review_out = read(run / "review_new.out") + "\n" + read(run / "prefilter.out")
    parsed_out = parse_review_stdout(review_out)
    pre_txt = read(run / "prefilter.out")
    score_txt = read(run / "score_new_v6.out")
    egress = read(run / "egress.log")

    # scores.json must be unchanged (v6 does not rewrite it)
    seed_scores = Path(os.environ.get("SCORES_JSON_SHA256", ""))
    scores_path = root / "deal-db" / "scores.json"
    scores_sha = sha256(scores_path)
    expected_scores_sha = (run / "scores.json.sha256.before").read_text().strip() if (run / "scores.json.sha256.before").exists() else os.environ.get("SCORES_JSON_SHA256")
    if expected_scores_sha and scores_sha and scores_sha != expected_scores_sha.strip():
        hard.append("scores.json changed during the shadow run; v6 must not rewrite it")

    if (run / "review_new.rc").exists():
        rc = int((run / "review_new.rc").read_text().strip() or "1")
        if rc != 0:
            hard.append(f"review_new.py exited {rc}")
    if (run / "score_new_v6.rc").exists():
        rc = int((run / "score_new_v6.rc").read_text().strip() or "1")
        if rc != 0:
            hard.append(f"score_new_v6.py exited {rc}")
    if (run / "prefilter.rc").exists():
        rc = int((run / "prefilter.rc").read_text().strip() or "1")
        if rc != 0:
            hard.append(f"appsumo_prefilter.py exited {rc}")

    deny = [ln for ln in egress.splitlines() if ln.startswith("DENY")]
    if deny:
        hard.append(f"egress guard denied {len(deny)} call(s) (non-AppSumo or non-GET)")

    allow_hosts = []
    for ln in egress.splitlines():
        if ln.startswith("ALLOW "):
            allow_hosts.append(ln)
            if "appsumo.com" not in ln.lower() and " py " not in ln:
                # ALLOW GET https://appsumo.com/...
                if not re.search(r"appsumo\.com", ln, re.I):
                    hard.append(f"egress allow line without appsumo.com: redacted")
                    break

    if idx.get("unreadable") not in (None, 0):
        warnings.append(f"unreadable deal pages: {idx['unreadable']}")
    if parsed_out.get("unreadable") not in (None, 0):
        warnings.append(f"review_new unreadable: {parsed_out['unreadable']}")

    new_deals = idx.get("new_deals") if idx.get("new_deals") is not None else -1
    if new_deals != a.expect_new:
        warnings.append(f"NEW deals={new_deals}, expected {a.expect_new} (catalog may have moved since the box catch-up)")

    if not sh_master["exists"]:
        hard.append("shadow v6-master-scores.csv missing")
    else:
        if sh_master["n"] < (box_master.get("n") or 0):
            hard.append(f"master shrank: shadow {sh_master['n']} < box {box_master['n']}")
        if sh_master["buy"] != 0 and box_master.get("buy", 0) == 0 and sh_master["buy"] > 0 and new_deals == 0:
            # a Buy appearing with 0 new deals would mean a rescore change; warn, not hard (price change possible)
            warnings.append(f"shadow Buy count is {sh_master['buy']} (box baseline was {box_master.get('buy', 0)})")
        notes.append({
            "master_box": {k: box_master[k] for k in ("n", "buy", "watch", "skip") if k in box_master},
            "master_shadow": {k: sh_master[k] for k in ("n", "buy", "watch", "skip")},
            "delta_rows": sh_master["n"] - box_master.get("n", 0),
        })

    # closest_to_buy: identical when master verdicts/scores unchanged
    box_c = base / "closest_to_buy.csv"
    sh_c = root / "deal-db" / "backtest-2026-10-29" / "closest_to_buy.csv"
    closest = {"box_sha": sha256(box_c), "shadow_sha": sha256(sh_c), "identical": False}
    if box_c.exists() and sh_c.exists():
        closest["identical"] = box_c.read_bytes() == sh_c.read_bytes()
        if not closest["identical"]:
            warnings.append("closest_to_buy.csv differs from the box baseline (expected if the master changed)")
    elif not sh_c.exists():
        warnings.append("shadow closest_to_buy.csv missing")

    no_news = "NO NEWS" in (pre_txt.splitlines()[0] if pre_txt.strip() else "")
    no_new_scores = "NO NEW SCORES" in score_txt or (not score_txt.strip() and new_deals == 0)

    report = {
        "ok": not hard,
        "hard_failures": hard,
        "warnings": warnings,
        "expect_new": a.expect_new,
        "shadow_index": idx,
        "review_stdout": parsed_out,
        "baseline_summary": {k: v for k, v in summary.items() if k != "exists" or v},
        "master": notes[0] if notes else {},
        "closest_to_buy": closest,
        "scores_json_sha256": scores_sha,
        "scores_json_unchanged": (not expected_scores_sha) or (scores_sha == expected_scores_sha.strip()),
        "prefilter_no_news": no_news,
        "score_no_new": bool(no_new_scores or "NO NEW SCORES" in score_txt),
        "egress_allow_lines": len([ln for ln in egress.splitlines() if ln.startswith("ALLOW")]),
        "egress_deny_lines": len(deny),
        "run_date": date,
    }
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    Path(a.out).write_text(json.dumps(report, indent=2) + "\n")
    # short stdout
    print("COMPARE", "PASS" if report["ok"] else "FAIL")
    print(f"  new_deals={new_deals} (expect {a.expect_new})  flagged={idx.get('flagged')}  unreadable={idx.get('unreadable')}")
    if sh_master["exists"]:
        print(f"  master shadow {sh_master['n']} rows  Buy={sh_master['buy']} Watch={sh_master['watch']} Skip={sh_master['skip']}")
        print(f"  master box    {box_master.get('n')} rows  Buy={box_master.get('buy')} Watch={box_master.get('watch')} Skip={box_master.get('skip')}")
    print(f"  closest_to_buy identical={closest['identical']}  scores.json unchanged={report['scores_json_unchanged']}")
    print(f"  egress allow={report['egress_allow_lines']} deny={report['egress_deny_lines']}")
    for w in warnings:
        print("  WARN", w)
    for h in hard:
        print("  HARD", h)
    return 0 if report["ok"] else 1

def _newest_date(new_dir: Path) -> str:
    dates = sorted(d.name for d in new_dir.iterdir() if d.is_dir() and re.fullmatch(r"\d{4}-\d{2}-\d{2}", d.name))
    return dates[-1] if dates else ""

def _run_date(run: Path, root: Path) -> str:
    if (run / "date.txt").exists():
        return (run / "date.txt").read_text().strip()
    return _newest_date(root / "deal-db" / "new")

if __name__ == "__main__":
    raise SystemExit(main())
