"""Label for deals that need a local runtime (desktop agent or local Chrome extension).

Examples: ZeroWork, ChromePilot. Companion extensions or optional desktop apps
on an otherwise cloud/API product are not enough by themselves.

This is label-only: runtime_note is a separate column and MUST NOT change the
v7 verdict, the same way budget_fit works. James t878u: keep these deals
visible under their score-based verdict.
"""
import re

REASON = "needs_local_runtime"

# Known products whose primary runtime is a desktop agent or local extension.
SLUGS = frozenset({"zerowork", "chromepilot"})
NAME_RX = re.compile(r"^(zerowork|chromepilot)\b", re.I)
# Tight phrases: the product itself is the local runtime, not "also has an app".
TEXT_RX = re.compile(
    r"\b(?:local chrome extension|desktop agent|"
    r"turn any chromium(?:-based)? browser into|"
    r"ai agent in your sidebar)\b",
    re.I,
)


def needs_local_runtime(slug="", name="", text=""):
    """True when this deal requires a desktop agent or local Chrome extension."""
    s = (slug or "").strip().lower()
    if s in SLUGS:
        return True
    n = (name or "").strip()
    if NAME_RX.search(n):
        return True
    return bool(TEXT_RX.search(" ".join([n, text or ""])))


def runtime_note(slug="", name="", text=""):
    """Column value: REASON or empty. Never a verdict."""
    return REASON if needs_local_runtime(slug, name, text) else ""
