#!/usr/bin/env python3
"""Static guardrail checks for the dashboard work (spec section 10, tests 6 and 10, plus part of 4).

Lives in tools/ on purpose: the AI-call grep covers pipeline/ and dashboard/, and this file has to
name the patterns it looks for.

  6  No AI or LLM calls: 0 hits for the patterns below in pipeline/ and dashboard/ (code and docs).
     Test fixtures copied from public AppSumo pages are skipped; they are data, not code.
 10  Box and PC untouched: no cron, scheduler entry, systemd unit, launchd/Task Scheduler job or
     box path in pipeline/, dashboard/ or the dashboard workflows.
  4  No secret-like literals in pipeline/ or dashboard/ (the bundle scan proper arrives with the
     frontend in Phase 4).
Exit 1 on any hit. Prints file:line and the rule only, never the matched text.
"""
import os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCAN_DIRS = ['pipeline', 'dashboard']
DASH_WORKFLOWS = ['.github/workflows/dashboard-ci.yml', '.github/workflows/investigate.yml']
SKIP_PARTS = {os.path.join('pipeline', 'tests', 'fixtures'), os.path.join('dashboard', 'netlify', 'functions', '_shared', 'product-facts.json'), os.path.join('dashboard', 'netlify', 'functions', '_shared', 'product-facts-extra.json'), 'node_modules', '.netlify', 'dist'}
TEXT_EXT = {'.py', '.md', '.json', '.csv', '.mts', '.ts', '.js', '.mjs', '.html', '.css', '.toml', '.yml', '.yaml',
            '.txt', '.sh'}

AI = re.compile(r'openai|anthropic|x\.ai\b|generativelanguage|workers-ai|/ai/', re.I)
BOX = [
    ('cron entry', re.compile(r'\bcrontab\b|^\s*[0-9*/,-]+\s+[0-9*/,-]+\s+[0-9*/,-]+\s+[0-9*/,-]+\s+[0-9*/,-]+\s+\S+/')),
    ('box scheduler', re.compile(r'jobs\.json')),
    ('systemd', re.compile(r'systemctl|\[Unit\]|\[Timer\]')),
    ('launchd / Task Scheduler', re.compile(r'launchctl|LaunchAgents|schtasks')),
    ('box path', re.compile(r'/workspace/')),
]
BOX_FILE = re.compile(r'\.(service|timer|plist)$|^crontab$')
SECRET = [
    ('GitHub token', re.compile(r'gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}')),
    ('bearer literal', re.compile(r'Bearer\s+[A-Za-z0-9._~+/-]{20,}')),
    ('private key', re.compile(r'-----BEGIN [A-Z ]*PRIVATE KEY-----')),
]


def files(dirs):
    for d in dirs:
        base = os.path.join(ROOT, d)
        if os.path.isfile(base):
            yield d
            continue
        for dp, dn, fn in os.walk(base):
            rel = os.path.relpath(dp, ROOT)
            dn[:] = [x for x in dn if os.path.join(rel, x) not in SKIP_PARTS and x not in SKIP_PARTS]
            for f in fn:
                item = os.path.join(rel, f)
                if item in SKIP_PARTS or f in SKIP_PARTS:
                    continue
                yield item


def lines(rel):
    if os.path.splitext(rel)[1] not in TEXT_EXT:
        return []
    with open(os.path.join(ROOT, rel), encoding='utf-8', errors='replace') as f:
        return f.read().splitlines()


def main():
    hits = []
    for rel in files(SCAN_DIRS):
        if BOX_FILE.search(os.path.basename(rel)):
            hits.append((rel, 0, 'box/PC unit file'))
        for n, line in enumerate(lines(rel), 1):
            if AI.search(line):
                hits.append((rel, n, 'AI call pattern (test 6)'))
            for name, rx in BOX + SECRET:
                if rx.search(line):
                    hits.append((rel, n, name))
    for rel in DASH_WORKFLOWS:
        if os.path.exists(os.path.join(ROOT, rel)):
            for n, line in enumerate(lines(rel), 1):
                for name, rx in BOX:
                    if rx.search(line):
                        hits.append((rel, n, name))
    for rel, n, rule in hits:
        print(f'{rel}:{n}: {rule}')
    print(f'guardrails: {len(hits)} hit(s)')
    return 1 if hits else 0


if __name__ == '__main__':
    sys.exit(main())
