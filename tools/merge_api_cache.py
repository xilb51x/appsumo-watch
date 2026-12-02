#!/usr/bin/env python3
"""Merge verify_api.py shard caches and retry queues into one cache + queue (AppSumo Watch v8.2).

Deterministic, stdlib only, no network. A slug keeps the record with the newest api_verified_at;
a slug that any shard verified leaves the retry queue. api_status is always one of the five values
(api_and_mcp, api, mcp, webhook_only, no_api); a record with any other status is dropped and counted.

  merge_api_cache.py --base data/appsumo/api-cache/api-verified-cache.json \
      --caches shard-*/api-verified-cache.json --queues shard-*/api-retry-queue.json \
      --out-cache data/appsumo/api-cache/api-verified-cache.json \
      --out-queue data/appsumo/api-cache/api-retry-queue.json
"""
import argparse, json, os, sys
from datetime import datetime, timezone

STATUSES = ('api_and_mcp', 'api', 'mcp', 'webhook_only', 'no_api')


def read(path, default):
    try:
        with open(path, encoding='utf-8') as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return default


def records(obj):
    return (obj.get('records') or {}) if isinstance(obj, dict) else {}


def merge(base, caches, queues):
    out, dropped = {}, 0
    for c in [base] + list(caches):
        for slug, rec in records(c).items():
            if not isinstance(rec, dict) or rec.get('api_status') not in STATUSES:
                dropped += 1
                continue
            old = out.get(slug)
            if old is None or str(rec.get('api_verified_at') or '') >= str(old.get('api_verified_at') or ''):
                out[slug] = rec
    q = {}
    for lst in queues:
        for item in lst if isinstance(lst, list) else []:
            s = item.get('slug')
            if s and s not in out:
                prev = q.get(s)
                if prev is None or str(item.get('last_try') or '') >= str(prev.get('last_try') or ''):
                    q[s] = item
    return out, sorted(q.values(), key=lambda x: x['slug']), dropped


def write(path, obj):
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    tmp = path + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(obj, f, indent=1, sort_keys=True)
        f.write('\n')
    os.replace(tmp, path)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--base', default='')
    ap.add_argument('--caches', nargs='*', default=[])
    ap.add_argument('--queues', nargs='*', default=[])
    ap.add_argument('--out-cache', required=True)
    ap.add_argument('--out-queue', required=True)
    a = ap.parse_args(argv)
    base = read(a.base, {}) if a.base else {}
    recs, queue, dropped = merge(base, [read(p, {}) for p in a.caches], [read(p, []) for p in a.queues])
    now = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    write(a.out_cache, dict(schema='api-verified/1', ttl_days=(base.get('ttl_days') if isinstance(base, dict) else None) or 30,
                            updated_at=now, records=dict(sorted(recs.items()))))
    write(a.out_queue, queue)
    by = {}
    for r in recs.values():
        by[r['api_status']] = by.get(r['api_status'], 0) + 1
    print(json.dumps({'records': len(recs), 'by_status': dict(sorted(by.items())), 'retry_queue': len(queue),
                      'dropped_bad_status': dropped}))
    return 0


if __name__ == '__main__':
    sys.exit(main())
