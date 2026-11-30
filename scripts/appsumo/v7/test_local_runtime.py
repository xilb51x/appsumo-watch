#!/usr/bin/env python3
"""Offline tests for the v7 runtime_note label. No network, no AI.

Detection stays; the label MUST NOT change the verdict (James t878u).
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from local_runtime import REASON, needs_local_runtime, runtime_note


def test_known_slugs():
    assert needs_local_runtime(slug="zerowork", name="ZeroWork")
    assert needs_local_runtime(slug="chromepilot", name="ChromePilot")
    assert needs_local_runtime(slug="ZeroWork")  # case of slug is normalized
    assert runtime_note(slug="zerowork", name="ZeroWork") == REASON
    assert runtime_note(slug="chromepilot") == REASON


def test_name_match():
    assert needs_local_runtime(name="ChromePilot")
    assert needs_local_runtime(name="ZeroWork AI TaskBots")
    assert runtime_note(name="ChromePilot") == REASON


def test_text_cues():
    assert needs_local_runtime(
        slug="other",
        name="Some Agent",
        text="Turn any Chromium browser into an AI agent. An AI agent in your sidebar.",
    )
    assert needs_local_runtime(text="This is a desktop agent for browser tasks.")
    assert needs_local_runtime(text="Requires a local Chrome extension to run.")
    assert runtime_note(text="Requires a local Chrome extension to run.") == REASON


def test_cloud_api_not_flagged():
    assert not needs_local_runtime(
        slug="opengraph",
        name="OpenGraph",
        text="Automate social previews for every page. Host them globally via API.",
    )
    assert runtime_note(slug="opengraph", name="OpenGraph",
                        text="Automate social previews for every page. Host them globally via API.") == ""
    assert not needs_local_runtime(
        slug="markupgo",
        name="MarkupGo",
        text="Automate your image and PDF conversions with a single, powerful API",
    )
    # Companion desktop app / mention of an extension is not enough.
    assert runtime_note(
        slug="stackby",
        name="Stackby",
        text="A spreadsheet-database hybrid. Also available as a desktop app.",
    ) == ""
    assert runtime_note(
        slug="neuronwriter",
        name="NEURONwriter",
        text="SEO editor with an optional Chrome extension for highlights.",
    ) == ""


def test_reason_constant():
    assert REASON == "needs_local_runtime"


def test_label_does_not_change_verdict():
    """If the full scorer is importable with box data, ZeroWork/ChromePilot stay Buy."""
    appsumo = Path("/workspace/appsumo")
    master = appsumo / "reports" / "v6-master-scores.csv"
    if not master.exists():
        print("skip test_label_does_not_change_verdict (no /workspace/appsumo master)")
        return
    sys.path.insert(0, str(HERE))
    sys.path.insert(0, str(appsumo / "v6"))
    sys.path.insert(0, str(appsumo / "deal-db"))
    import score_v7 as V
    V.OUT = "/tmp/v7-runtime-note-unwritten.csv"
    from common import load_master, load_deals, load_cbdo, load_seen
    M = {m["slug"]: m for m in load_master()}
    D, CB, SEEN = load_deals(), load_cbdo(), load_seen()
    for slug in ("zerowork", "chromepilot"):
        m = M[slug]
        z = V.score(m, D.get(slug), CB.get(slug), SEEN.get(slug))
        assert z["v"] == "Buy", (slug, z["v"], z["why"])
        assert "needs_local_runtime" not in z["why"], z["why"]
        assert z["runtime_note"] == REASON, z
    z = V.score(M["opengraph"], D.get("opengraph"), CB.get("opengraph"), SEEN.get("opengraph"))
    assert z["v"] == "Buy"
    assert z["runtime_note"] == ""


def main():
    tests = [
        test_known_slugs,
        test_name_match,
        test_text_cues,
        test_cloud_api_not_flagged,
        test_reason_constant,
        test_label_does_not_change_verdict,
    ]
    for fn in tests:
        fn()
        print("ok", fn.__name__)
    print(f"{len(tests)}/{len(tests)} passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
