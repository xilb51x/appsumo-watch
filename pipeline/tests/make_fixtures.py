"""Rebuild pipeline/tests/fixtures/data/ from the appsumo-data branch.

Run from the repo root after `git fetch origin appsumo-data`:
    python3 pipeline/tests/make_fixtures.py [REF]   (default REF: origin/appsumo-data)

It copies a handful of slugs, trimmed to the fields ncb_sync.py reads, in the same
layout as the data branch. It never reads appsumo/capabilities.csv: the owned-tools
fixture is synthetic (see fixtures/data/appsumo/capabilities.csv).
"""
import csv, io, json, os, subprocess, sys

SLUGS = ['brainer', 'opengraph', 'apix-drive', 'aahsheet', 'zerowork', 'joyqr']
RUN_ID = '46492185822'
RUN_DATE = '2026-11-30'
DETAIL_KEEP = ['slug', 'url', 'http', 'fetched_at', 'name', 'price', 'original_price', 'refundable_days',
               'review_count', 'average_rating', 'dates', 'is_ending_soon', 'has_ended', 'deal_status',
               'browse_deal_status', 'listing_type', 'product_url', 'taxonomy', 'top_reviews',
               'reviews_summary', 'qa_red_flags', 'faqs']
V6_KEEP = ['slug', 'why', 'missing_piece', 'argue_against', 'refund_or_cancel', 'deadline_iso', 'entry_price',
           'first_scored', 'last_scored']
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fixtures', 'data')


def show(ref, path):
    return subprocess.run(['git', 'show', f'{ref}:{path}'], check=True, capture_output=True, text=True).stdout


def ls(ref, path):
    out = subprocess.run(['git', 'ls-tree', '-r', '--name-only', ref, path], check=True, capture_output=True,
                         text=True).stdout
    return out.split()


def write(rel, text):
    p = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w', encoding='utf-8', newline='') as f:
        f.write(text)


def trim_detail(d):
    out = {k: d.get(k) for k in DETAIL_KEEP if k in d}
    out['top_reviews'] = [{'title': r.get('title'), 'created': r.get('created'), 'rating': r.get('rating'),
                           'text': (r.get('text') or '')[:160]} for r in (d.get('top_reviews') or [])[:2]]
    out['reviews_summary'] = (d.get('reviews_summary') or '')[:200]
    out['faqs'] = [{'q': '(trimmed)', 'a': '(trimmed)'}] * len(d.get('faqs') or [])
    tax = d.get('taxonomy') or {}
    out['taxonomy'] = {k: tax.get(k) for k in ('group', 'category', 'subcategory')}
    return out


def csv_subset(text, keep_cols=None):
    rows = list(csv.DictReader(io.StringIO(text)))
    cols = keep_cols or list(rows[0].keys())
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=cols, extrasaction='ignore', lineterminator='\n')
    w.writeheader()
    for r in rows:
        if r['slug'] in SLUGS:
            w.writerow(r)
    return buf.getvalue()


def main():
    ref = sys.argv[1] if len(sys.argv) > 1 else 'origin/appsumo-data'
    seen = json.loads(show(ref, 'appsumo/deal-db/seen.json'))
    sub = {s: seen['deals'][s] for s in SLUGS}
    write('appsumo/deal-db/seen.json', json.dumps(
        {'updated': seen['updated'], 'count': sum(1 for v in sub.values() if v['status'] == 'current'),
         'deals': sub}, indent=1) + '\n')
    files = ls(ref, 'appsumo/deal-db/raw') + ls(ref, 'appsumo/deal-db/new')
    for f in files:
        if f.endswith('.json') and os.path.basename(f)[:-5] in SLUGS:
            write(f, json.dumps(trim_detail(json.loads(show(ref, f))), indent=1) + '\n')
    write('appsumo/reports/v7-master-scores.csv', csv_subset(show(ref, 'appsumo/reports/v7-master-scores.csv')))
    write('appsumo/reports/v8-master-scores.csv', csv_subset(show(ref, 'appsumo/reports/v8-master-scores.csv')))
    write('appsumo/reports/v6-master-scores.csv',
          csv_subset(show(ref, 'appsumo/reports/v6-master-scores.csv'), V6_KEEP))
    man = json.loads(show(ref, f'runs/{RUN_DATE}/{RUN_ID}/manifest.json'))
    man.pop('sha256', None)
    write(f'runs/{RUN_DATE}/{RUN_ID}/manifest.json', json.dumps(man, indent=2) + '\n')
    write('shadow/latest-manifest.json', json.dumps(man, indent=2) + '\n')
    print(f'fixtures written to {OUT}')


if __name__ == '__main__':
    main()
