#!/usr/bin/env python3
"""Offline regression test (AW-14, Dec 10 2026): score_new_v6.py must score new deals and survive a re-price
when full-reassess/facts_*.jsonl and reassess_ALL.csv are absent (as on the appsumo-data branch).
Before the fix, the re-price path raised FileNotFoundError and aborted the run: no new deal was scored Dec 1-10."""
import csv, json, os, re, shutil, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); REPO_SCRIPTS = os.path.dirname(HERE)
root = tempfile.mkdtemp(prefix='aw14-')
try:
    for d in ('v6', 'deal-db', 'reports'): os.makedirs(os.path.join(root, d))
    for f in os.listdir(HERE):
        if f.endswith('.py') and not f.startswith('test_'): shutil.copy(os.path.join(HERE, f), os.path.join(root, 'v6', f))
    for f in ('asdeal', 'review_new', 'score', 'score_v4', 'judgments'):
        shutil.copy(os.path.join(REPO_SCRIPTS, 'deal-db', f + '.py'), os.path.join(root, 'deal-db', f + '.py'))
    for sub in ('v6', 'deal-db'):                       # the scripts hard-code /workspace/appsumo
        for f in os.listdir(os.path.join(root, sub)):
            p = os.path.join(root, sub, f)
            if f.endswith('.py'):
                txt = open(p).read().replace('/workspace/appsumo', root); open(p, 'w').write(txt)
    page = json.load(open(os.path.join(HERE, 'fixtures', 'off-grid-ai-page.json')))
    os.makedirs(os.path.join(root, 'deal-db', 'new', '2026-12-06'))
    json.dump(page, open(os.path.join(root, 'deal-db', 'new', '2026-12-06', 'off-grid-ai.json'), 'w'))
    seen = {'deals': {'off-grid-ai': {'name': 'Off Grid AI', 'price': 34.99, 'plus_price': 31.49, 'rating': 4.3, 'reviews': 10,
            'end_date': None, 'ending_soon': False, 'status': 'current', 'subcategory': 'ai-notetakers', 'is_labs': True,
            'first_seen': '2026-12-01', 'last_seen': '2026-12-10', 'tiers': [['Pro lifetime', 34.99]]}}}
    json.dump(seen, open(os.path.join(root, 'deal-db', 'seen.json'), 'w'))
    master = os.path.join(root, 'reports', 'v6-master-scores.csv'); open(master, 'w').write('rank_v6,slug\n')
    env = dict(os.environ, V6_MASTER=master)
    run = lambda: subprocess.run([sys.executable, os.path.join(root, 'v6', 'score_new_v6.py')], capture_output=True, text=True, env=env)
    r = run(); assert r.returncode == 0, r.stderr[-600:]
    assert 'SCORED Off Grid AI' in r.stdout, r.stdout
    rows = list(csv.DictReader(open(master))); assert [x['slug'] for x in rows] == ['off-grid-ai'], rows
    # force the re-price path (needs the missing seed files before the fix)
    rows[0]['price_sig'] = 'stale-signature'
    with open(master, 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
    assert not os.path.exists(os.path.join(root, 'deal-db', 'full-reassess'))
    r = run(); assert r.returncode == 0, 'reprice path crashed: ' + r.stderr[-600:]
    assert 'RESCORED Off Grid AI' in r.stdout, r.stdout
    print('test_score_new_v6_missing_seeds OK')
finally:
    shutil.rmtree(root, ignore_errors=True)
