"""Shared loaders for the v7 proposal. Plain Python, read-only on all v6 files. No AI/model calls."""
import csv, glob, json, os, re, sys
A = '/workspace/appsumo'; DB = f'{A}/deal-db'
MASTER = f'{A}/reports/v6-master-scores.csv'
sys.path.insert(0, DB)
import judgments as J

def load_master(): return list(csv.DictReader(open(MASTER)))
def load_cbdo(): return {r['slug']: r for r in csv.DictReader(open(f'{DB}/full-reassess/reassess_ALL.csv'))}
def load_seen(): return json.load(open(f'{DB}/seen.json')).get('deals', {})
def load_deals():
    """newest stored deal json per slug (deal-db/raw first, then deal-db/new/<date> in date order: last wins)."""
    lat = {}
    for p in sorted(glob.glob(f'{DB}/raw/*.json')) + sorted(glob.glob(f'{DB}/new/*/*.json')):
        lat[os.path.basename(p)[:-5]] = p
    out = {}
    for s, p in lat.items():
        try: out[s] = json.load(open(p)); out[s]['_file'] = p
        except Exception: pass
    return out
def load_owned_usefulness():
    u = {}
    for c in csv.DictReader(open(f'{A}/capabilities.csv')):
        s = re.sub(r'.*/products/', '', c['appsumo_url']).strip('/ ')
        if s: u[s] = (c['name'], c['usefulness_rerated'])
    return u
def rank(v):
    o = sorted(range(len(v)), key=lambda i: v[i]); r = [0.0] * len(v); i = 0
    while i < len(o):
        j = i
        while j + 1 < len(o) and v[o[j + 1]] == v[o[i]]: j += 1
        for k in range(i, j + 1): r[o[k]] = (i + j) / 2
        i = j + 1
    return r
def spearman(a, b):
    ra, rb = rank(a), rank(b); n = len(a); ma = sum(ra) / n; mb = sum(rb) / n
    c = sum((x - ma) * (y - mb) for x, y in zip(ra, rb))
    d = (sum((x - ma) ** 2 for x in ra) * sum((y - mb) ** 2 for y in rb)) ** .5
    return round(c / d, 3) if d else float('nan')
