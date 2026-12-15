#!/usr/bin/env python3
"""Watch AppSumo's public Q&A for founder answers about API access and credits.

Read-only and public data only: it fetches product pages (no login, never posts). James asks a
question on AppSumo himself; this script notices when the founder answers.

Watch set: live Buy/Watch/Test deals whose API or credit facts are still open (api_status no_api or
blank, api check pending, or credit_model unclear_capacity). Deals with an unanswered API/credit
question go first, then never-checked deals, then the oldest checks. At most --max pages per run.

State file (appsumo-data): appsumo/deal-db/qa-watch.json
  {"updated": "YYYY-MM-DD", "deals": {slug: {"checked": date, "topics": [...],
     "answered": [{created, title, question, answer, topic}], "waiting": [{created, title, question, topic}]}}}
ncb_sync.py mirrors each deal's entry into deal_details.qa_answers_json.
"""
import argparse, csv, datetime, json, os, re, sys
from concurrent.futures import ThreadPoolExecutor

TOPICS = {
    'api': re.compile(r'\b(api|apis|webhooks?|zapier|make\.com|n8n|mcp|integrat\w*|endpoint\w*|sdk)\b', re.I),
    'credits': re.compile(r'\b(credits?|limits?|quotas?|usage|refill\w*|tokens?|runs? per|per month|monthly)\b', re.I),
}
GONE = {'gone', 'not in listing (page only)'}
KEEP = 10  # answered / waiting items kept per deal
EMAIL_RE = re.compile(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}')


def clean(text, limit):
    return EMAIL_RE.sub('[redacted]', re.sub(r'\s+', ' ', text or '').strip())[:limit]


def topics_of(text):
    return [t for t, rx in TOPICS.items() if rx.search(text or '')]


def open_topics(row):
    out = []
    if row.get('api_status') in ('no_api', '') or row.get('api_verify_state') == 'pending':
        out.append('api')
    if row.get('credit_model') in ('unclear_capacity', ''):
        out.append('credits')
    return out


def watch_rows(v8_csv, seen):
    rows = {}
    with open(v8_csv, newline='', encoding='utf-8') as f:
        for r in csv.DictReader(f):
            slug = r.get('slug') or ''
            if r.get('v8_verdict') not in ('Buy', 'Watch', 'Test'):
                continue
            s = seen.get(slug)
            if not s or s.get('status') in GONE:
                continue
            t = open_topics(r)
            if t:
                rows[slug] = t
    return rows


def pick(rows, state, limit):
    def key(slug):
        st = state.get(slug) or {}
        waiting = 0 if st.get('waiting') else 1
        return (waiting, st.get('checked') or '', slug)
    return sorted(rows, key=key)[:limit]


def merge(old, questions, topics, today):
    """Fold the newest page questions into the deal's state. Answers win over waiting copies."""
    answered = {(a['created'], a['title']): a for a in (old.get('answered') or [])}
    waiting = {(w['created'], w['title']): w for w in (old.get('waiting') or [])}
    for q in questions or []:
        text = (q.get('title') or '') + ' ' + (q.get('text') or '')
        hit = topics_of(text)
        if not hit:
            continue
        k = (q.get('created') or '', clean(q.get('title'), 200))
        item = {'created': k[0], 'title': k[1], 'question': clean(q.get('text'), 500), 'topic': hit[0]}
        if q.get('founder_replied') and q.get('founder_reply'):
            answered[k] = dict(item, answer=clean(q.get('founder_reply'), 500))
            waiting.pop(k, None)
        elif k not in answered:
            waiting[k] = item
    newest = lambda d: sorted(d.values(), key=lambda x: (x['created'], x['title']), reverse=True)[:KEEP]
    return {'checked': today, 'topics': topics, 'answered': newest(answered), 'waiting': newest(waiting)}


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--appsumo-root', required=True)
    ap.add_argument('--scripts', required=True, help='scripts/appsumo (for deal-db/asdeal.py)')
    ap.add_argument('--date', default=datetime.date.today().isoformat())
    ap.add_argument('--max', type=int, default=int(os.environ.get('APPSUMO_QA_WATCH_MAX') or 60))
    a = ap.parse_args(argv)
    sys.path.insert(0, os.path.join(a.scripts, 'deal-db'))
    import asdeal  # noqa: E402

    root = a.appsumo_root
    seen = (json.load(open(os.path.join(root, 'deal-db', 'seen.json'))) or {}).get('deals') or {}
    rows = watch_rows(os.path.join(root, 'reports', 'v8-master-scores.csv'), seen)
    path = os.path.join(root, 'deal-db', 'qa-watch.json')
    state = (json.load(open(path)) if os.path.exists(path) else {}).get('deals') or {}
    # Deals that left the watch set keep their answers (still useful on the dashboard).
    todo = pick(rows, state, max(0, a.max))
    fetched = errors = 0
    with ThreadPoolExecutor(4) as ex:
        for slug, (d, err) in zip(todo, ex.map(lambda s: asdeal.fetch_deal(s, retries=2), todo)):
            if not d:
                errors += 1
                continue
            fetched += 1
            state[slug] = merge(state.get(slug) or {}, d.get('top_questions'), rows[slug], a.date)
    with open(path, 'w', encoding='utf-8') as f:
        json.dump({'updated': a.date, 'deals': dict(sorted(state.items()))}, f, indent=1, ensure_ascii=False)
    answered = sum(1 for s in state.values() if s.get('answered'))
    print(f'qa_watch: watch set {len(rows)}, checked {fetched}, errors {errors}, deals with founder answers {answered}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
