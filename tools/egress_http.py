"""Defense-in-depth: block Python HTTP to anything but *.appsumo.com GET/HEAD.

Loaded via PYTHONPATH + PYTHONSTARTUP or sitecustomize path. The live pipeline
uses curl (wrapped), not urllib; this catches accidental imports and also
refuses notifier hosts.
"""
from __future__ import annotations

import http.client, os, re

HOST_RE = re.compile(r"(^|\.)appsumo\.com$", re.I)
BLOCK = (
    "pushover.net", "resend.com", "ntfy.sh", "hooks.slack.com",
    "api.telegram.org", "discord.com", "discordapp.com",
    "api.grok.com", "grok-inbox",
)
_orig = http.client.HTTPConnection.putrequest
LOG = os.environ.get("EGRESS_LOG", "egress.log")

def _log(msg: str) -> None:
    try:
        with open(LOG, "a", encoding="utf-8") as f:
            f.write(msg.rstrip() + "\n")
    except OSError:
        pass

def _guarded(self, method, url, *a, **k):
    host = (getattr(self, "host", "") or "").lower()
    m = (method or "").upper()
    bad = None
    if any(host == b or host.endswith("." + b) or b in host for b in BLOCK):
        bad = "blocked host"
    elif not HOST_RE.search(host or ""):
        bad = "host not allowed"
    elif m not in ("GET", "HEAD"):
        bad = "method not allowed"
    if bad:
        _log(f"DENY py {bad} {m} {host} {str(url).split('?',1)[0]}")
        raise PermissionError(f"SHADOW EGRESS GUARD: {bad}: {m} {host}")
    _log(f"ALLOW py {m} {host}")
    return _orig(self, method, url, *a, **k)

http.client.HTTPConnection.putrequest = _guarded
os.environ.setdefault("SHADOW_EGRESS_HTTP", "on")
