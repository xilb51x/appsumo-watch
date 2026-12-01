#!/usr/bin/env python3
"""Fetch one public AppSumo product page and write the extracted JSON.

Slug is INVESTIGATE_SLUG. Destination file is INVESTIGATE_OUT. Both are checked
before any network call. The fetch goes through scripts/appsumo/deal-db/asdeal.py,
which issues an HTTPS GET for https://appsumo.com/products/<slug>/.
"""
import os
import sys

SLUG_RE_SRC = r'^[a-z0-9-]{1,80}$'


def die(msg, code=2):
    print(msg, file=sys.stderr)
    return code


def checked_slug(raw):
    import re
    if not isinstance(raw, str) or not re.fullmatch(SLUG_RE_SRC, raw):
        return None
    return raw


def checked_out(slug, raw):
    if not raw:
        return None
    path = os.path.abspath(raw)
    if os.path.basename(path) != slug + '.json':
        return None
    return path


def main(argv=None):
    del argv
    slug = checked_slug(os.environ.get('INVESTIGATE_SLUG', ''))
    if slug is None:
        return die('invalid slug')
    out = checked_out(slug, os.environ.get('INVESTIGATE_OUT', ''))
    if out is None:
        return die('invalid output path')
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    sys.path.insert(0, os.path.join(root, 'scripts', 'appsumo', 'deal-db'))
    import asdeal
    deal, err = asdeal.fetch_deal(slug)
    if deal is None:
        short = (err or 'fetch failed').replace('\n', ' ')[:180]
        return die('fetch failed: ' + short)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    import json
    with open(out, 'w', encoding='utf-8') as f:
        json.dump(deal, f, ensure_ascii=False, indent=1)
        f.write('\n')
    print('fetched ' + slug)
    return 0


if __name__ == '__main__':
    sys.exit(main())
