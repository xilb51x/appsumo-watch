#!/usr/bin/env python3
"""Offline tests for the v7 needs_local_runtime Skip rule. No network, no AI."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from local_runtime import REASON, needs_local_runtime


def test_known_slugs():
    assert needs_local_runtime(slug="zerowork", name="ZeroWork")
    assert needs_local_runtime(slug="chromepilot", name="ChromePilot")
    assert needs_local_runtime(slug="ZeroWork")  # case of slug is normalized


def test_name_match():
    assert needs_local_runtime(name="ChromePilot")
    assert needs_local_runtime(name="ZeroWork AI TaskBots")


def test_text_cues():
    assert needs_local_runtime(
        slug="other",
        name="Some Agent",
        text="Turn any Chromium browser into an AI agent. An AI agent in your sidebar.",
    )
    assert needs_local_runtime(text="This is a desktop agent for browser tasks.")
    assert needs_local_runtime(text="Requires a local Chrome extension to run.")


def test_cloud_api_not_flagged():
    assert not needs_local_runtime(
        slug="opengraph",
        name="OpenGraph",
        text="Automate social previews for every page. Host them globally via API.",
    )
    assert not needs_local_runtime(
        slug="markupgo",
        name="MarkupGo",
        text="Automate your image and PDF conversions with a single, powerful API",
    )
    # Companion desktop app / mention of an extension is not enough.
    assert not needs_local_runtime(
        slug="stackby",
        name="Stackby",
        text="A spreadsheet-database hybrid. Also available as a desktop app.",
    )
    assert not needs_local_runtime(
        slug="neuronwriter",
        name="NEURONwriter",
        text="SEO editor with an optional Chrome extension for highlights.",
    )


def test_reason_constant():
    assert REASON == "needs_local_runtime"


def main():
    tests = [
        test_known_slugs,
        test_name_match,
        test_text_cues,
        test_cloud_api_not_flagged,
        test_reason_constant,
    ]
    for fn in tests:
        fn()
        print("ok", fn.__name__)
    print(f"{len(tests)}/{len(tests)} passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
