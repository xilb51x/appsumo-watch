#!/usr/bin/env python3
"""Scan a dashboard publish directory and the esbuild function bundle (spec test 4).

  python3 tools/scan_dashboard_bundle.py CLIENT_DIR SERVER_DIR

CLIENT_DIR is what the browser can download. It must not contain NCB_, Bearer,
a GitHub token, or a private key.

SERVER_DIR is the function bundle. The env names NCB_INSTANCE, NCB_READ_KEY and
NCB_SECRET_KEY may appear there. A token after Bearer, a GitHub token, or any
other NCB_ name may not.

Prints file:line and the rule only, never the matched text. Exit 1 on a hit.
"""
import os
import re
import sys

TOKEN = re.compile(r'gh[pousr]_[A-Za-z0-9]{8,}|github_pat_[A-Za-z0-9_]{8,}')
BEARER = re.compile(r'Bearer\s+[A-Za-z0-9._~+/-]{8,}')
PRIVATE = re.compile(r'-----BEGIN [A-Z ]*PRIVATE KEY-----')
NCB_NAME = re.compile(r'NCB_[A-Z0-9_]+')
ALLOWED_NCB = {'NCB_INSTANCE', 'NCB_READ_KEY', 'NCB_SECRET_KEY'}
TEXT_EXT = {'.html', '.css', '.js', '.mjs', '.json', '.txt', '.svg', '.map'}


def files(root):
    for dp, dn, fn in os.walk(root):
        dn[:] = [name for name in dn if name != 'node_modules']
        for name in fn:
            yield os.path.join(dp, name)


def scan(path, server):
    hits = []
    ext = os.path.splitext(path)[1].lower()
    if ext not in TEXT_EXT:
        return hits
    try:
        lines = open(path, encoding='utf-8', errors='replace').read().splitlines()
    except OSError as err:
        return [(path, 0, f'unreadable ({err.__class__.__name__})')]
    for n, line in enumerate(lines, 1):
        if TOKEN.search(line):
            hits.append((path, n, 'GitHub token'))
        if PRIVATE.search(line):
            hits.append((path, n, 'private key'))
        if server:
            if BEARER.search(line):
                hits.append((path, n, 'bearer token'))
            for name in NCB_NAME.findall(line):
                if name not in ALLOWED_NCB:
                    hits.append((path, n, 'unexpected NCB_ name'))
        else:
            if 'Bearer' in line:
                hits.append((path, n, 'Bearer in client bundle'))
            if 'NCB_' in line:
                hits.append((path, n, 'NCB_ in client bundle'))
    return hits


def main(argv):
    if len(argv) != 3 or not os.path.isdir(argv[1]) or not os.path.isdir(argv[2]):
        print('usage: scan_dashboard_bundle.py CLIENT_DIR SERVER_DIR', file=sys.stderr)
        return 2
    hits = []
    for path in files(argv[1]):
        hits.extend(scan(path, server=False))
    for path in files(argv[2]):
        hits.extend(scan(path, server=True))
    for path, n, rule in hits:
        print(f'{path}:{n}: {rule}')
    print(f'bundle scan: {len(hits)} hit(s)')
    return 1 if hits else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
