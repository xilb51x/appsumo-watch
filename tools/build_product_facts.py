#!/usr/bin/env python3
"""Build a compact product-facts JSON from local AppSumo deal scrapes.

Used by the dashboard deal API so the Detail "What it does" section can quote
real listing fields (overview, features, best-for) without an NCB schema change.
No secrets. Emails are redacted. Does not read or write NCB.

  python3 tools/build_product_facts.py --out dashboard/netlify/functions/_shared/product-facts.json DIR [DIR ...]
"""
from __future__ import annotations

import argparse, glob, json, os, re, sys

EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}|<proxied-alias-redacted>")
GENERIC_FEATURE = re.compile(
    r"^(users?|seats?|codes?|credits?|one-time credits|sync|connected apps|license|byok( \(unlimited credits\))?)$",
    re.I,
)


def scrub(text):
    if not isinstance(text, str):
        return text
    return EMAIL_RE.sub("[redacted]", text).strip()


def nonempty(value):
    if value is None or value == "" or value == [] or value == {}:
        return False
    if isinstance(value, list) and all(not x for x in value):
        return False
    return True


def as_list(value, limit):
    if isinstance(value, str) and value.strip():
        value = [value]
    if not isinstance(value, list):
        return []
    out, seen = [], set()
    for item in value:
        text = scrub(item if isinstance(item, str) else "")
        if not text:
            continue
        key = text.lower()
        if key in seen:
            continue
        seen.add(key)
        out.append(text)
        if len(out) >= limit:
            break
    return out


def clean_features(values, limit=12):
    out, seen = [], set()
    for item in as_list(values, 80):
        if GENERIC_FEATURE.match(item) or len(item) < 4:
            continue
        key = item.lower()
        if key in seen:
            continue
        seen.add(key)
        out.append(item)
        if len(out) >= limit:
            break
    return out


def first_paragraph(text, limit=900):
    text = scrub(text or "")
    if not text:
        return ""
    # Keep a little more than the UI will show; format.js picks the sentences.
    text = re.sub(r"\s+", " ", text).strip()
    # Cut marketing "TL;DR" tails; the UI only needs the opening sentences.
    text=re.split(r"\bTL;DR\b", text, maxsplit=1, flags=re.I)[0].strip()
    return text[:limit]


def load_dirs(dirs):
    by = {}
    for root in dirs:
        for path in glob.glob(os.path.join(root, "**", "*.json"), recursive=True):
            if "ended-watch" in path:
                continue
            try:
                row = json.load(open(path, encoding="utf-8"))
            except (OSError, json.JSONDecodeError):
                continue
            if not isinstance(row, dict):
                continue
            slug = row.get("slug") or os.path.splitext(os.path.basename(path))[0]
            if not isinstance(slug, str) or not slug:
                continue
            mtime = os.path.getmtime(path)
            if slug not in by or mtime > by[slug][0]:
                by[slug] = (mtime, row)
    return {slug: row for slug, (_, row) in by.items()}


def compact(row):
    attrs = row.get("attributes") if isinstance(row.get("attributes"), dict) else {}
    facts = {}
    tagline = first_paragraph(row.get("card_description") or "", 300)
    overview = first_paragraph(row.get("overview_text") or "", 500)
    if not overview:
        overview = first_paragraph(row.get("story_text") or "", 500)
    features = clean_features(row.get("features") or row.get("common_features") or [], limit=8)
    best_for = as_list(attrs.get("best_for"), 6)
    alternatives = as_list(attrs.get("alternative_to"), 6)
    integrations = as_list(attrs.get("integrations"), 8)
    category = ""
    for key in ("subcategory", "category", "group"):
        items = as_list(attrs.get(key), 1)
        if items:
            category = items[0]
            break
    terms = []
    for item in as_list(row.get("terms"), 8):
        low = item.lower()
        if "activate your license" in low or "no codes, no stacking" in low:
            continue
        if "upgrade or downgrade" in low:
            continue
        terms.append(item)
        if len(terms) >= 3:
            break
    if tagline:
        facts["tagline"] = tagline
    if overview:
        facts["overview"] = overview
    if features:
        facts["features"] = features
    if best_for:
        facts["best_for"] = best_for
    if alternatives:
        facts["alternatives"] = alternatives
    if integrations:
        facts["integrations"] = integrations
    if category:
        facts["category"] = category
    if terms:
        facts["terms"] = terms
    return facts


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out", required=True)
    ap.add_argument("dirs", nargs="+")
    args = ap.parse_args(argv)
    rows = load_dirs(args.dirs)
    out = {}
    for slug, row in sorted(rows.items()):
        facts = compact(row)
        if facts:
            out[slug] = facts
    dest = os.path.abspath(args.out)
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    with open(dest, "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, separators=(",", ":"))
        fh.write("\n")
    print(f"wrote {len(out)} slugs ({os.path.getsize(dest)} bytes) to {dest}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
