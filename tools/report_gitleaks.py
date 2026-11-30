#!/usr/bin/env python3
"""Print gitleaks findings (metadata only; never Match/Secret) and exit 1 if any."""
from __future__ import annotations

import json
import sys
from pathlib import Path


def main(argv: list[str]) -> int:
    if len(argv) != 3:
        print("usage: report_gitleaks.py TREE REPORT.json", file=sys.stderr)
        return 2
    tree, report = argv[1], argv[2]
    hits = json.loads(Path(report).read_text() or "[]")
    if not hits:
        print(f"gitleaks clean: {tree}")
        return 0
    print(f"gitleaks hits in {tree}: {len(hits)}", file=sys.stderr)
    for h in hits:
        print(
            f"  RuleID={h.get('RuleID')} File={h.get('File')} "
            f"Line={h.get('StartLine')} Fingerprint={h.get('Fingerprint')}",
            file=sys.stderr,
        )
    return 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
