"""Shared AppSumo deal fetch + extract helpers (used by fetch_all.py and review_new.py).
Source: public deal pages https://appsumo.com/products/<slug>/ (Next.js __NEXT_DATA__ JSON)
and the listing API https://appsumo.com/api/v2/deals/esbrowse/?sort=latest&per_page=50&page=N
No login, no cart, no payment. Read-only."""
import re, json, subprocess, html, time
UA = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/128 Safari/537.36'
BASE = 'https://appsumo.com'

def curl(url, timeout=40):
    p = subprocess.run(['curl', '-s', '-L', '-A', UA, '--compressed', '--max-time', str(timeout),
                        '-w', '\n__HTTP__%{http_code}', url], capture_output=True, text=True)
    out = p.stdout
    code = out.rsplit('__HTTP__', 1)[-1].strip() if '__HTTP__' in out else '000'
    return code, out.rsplit('\n__HTTP__', 1)[0]

def esbrowse_all(sort='latest', per_page=50):
    deals, page = [], 1
    while True:
        code, t = curl(f'{BASE}/api/v2/deals/esbrowse/?sort={sort}&per_page={per_page}&page={page}')
        d = json.loads(t)
        deals += d.get('deals', [])
        if page >= d['meta']['total_pages']:
            break
        page += 1
        time.sleep(0.5)
    seen, out = set(), []
    for x in deals:
        if x['slug'] not in seen:
            seen.add(x['slug']); out.append(x)
    return out

def next_data(t):
    m = re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', t, re.S)
    return json.loads(m.group(1)) if m else None

def strip(s):
    if s is True: return 'Yes'
    if s is False: return 'No'
    if s is None or s == '': return ''
    s = str(s)
    s = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', s, flags=re.S)
    s = re.sub(r'<br\s*/?>|</p>|</li>|</h\d>', '\n', s)
    s = re.sub(r'<li[^>]*>', '- ', s)
    s = re.sub(r'<[^>]+>', ' ', s)
    s = html.unescape(s)
    s = re.sub(r'[ \t\r\f\v]+', ' ', s)
    return re.sub(r'\n\s*\n+', '\n', s).strip()

API_RE = {
    'api': r'\bAPI\b|REST\b|developer access|API key',
    'mcp': r'\bMCP\b|model context protocol',
    'webhook': r'webhook',
    'zapier': r'zapier',
    'make': r'\bMake(\.com)?\b(?! sure| it| your| the| a )|integromat',
    'n8n': r'\bn8n\b',
    'pabbly': r'pabbly',
}
NEG_API = r'(no|without|not include[sd]?|excluded?|isn.t included|not available)[^.\n]{0,40}\b(API|MCP|webhook)'

def flags(text):
    f = {k: bool(re.search(v, text or '', re.I)) for k, v in API_RE.items()}
    f['api_negated'] = bool(re.search(NEG_API, text or '', re.I))
    return f

RED = r'refund|not work|doesn.t work|broken|bug|crash|slow|scam|dead|shut ?down|unrespons|no (reply|response|answer)|disappoint|misleading|price increase|lifetime\?|still waiting|roadmap|missing|limit|cancel|downtime|ignored|false|deprecat|sunset|rug'

def comment_digest(c, partner_ids):
    kids = c.get('children') or []
    founder = [k for k in kids if k.get('user_id') in partner_ids]
    return {
        'title': c.get('title'), 'created': (c.get('created') or '')[:10],
        'text': strip(c.get('comment'))[:700],
        'rating': c.get('rating'), 'up_votes': c.get('up_votes'),
        'founder_replied': bool(founder),
        'founder_reply': strip(founder[0].get('comment'))[:500] if founder else None,
        'reply_count': len(kids),
        'red_flag_terms': sorted(set(m.lower() for m in re.findall(RED, (c.get('title') or '') + ' ' + (c.get('comment') or ''), re.I)))[:8],
    }

def extract(slug, pp, http_code='200'):
    D = pp['deal']
    partner_ids = set(D.get('partner_user_ids') or [])
    plans = []
    plan_by_id = {}
    for p in sorted(D.get('plans') or [], key=lambda p: (p.get('tier') or 0, float(p.get('price') or 0))):
        feats = [strip(f.get('feature')) for f in p.get('plan_features') or [] if strip(f.get('feature'))]
        e = {'id': p['id'], 'name': p.get('public_name'), 'tier': p.get('tier'), 'plan_type': p.get('plan_type'),
             'interval': p.get('interval'), 'interval_count': p.get('interval_count'),
             'price': float(p.get('price') or 0), 'original_price': float(p.get('original_price') or 0),
             'codes': p.get('codes'), 'is_active': p.get('is_active'), 'is_plus_tier': p.get('is_plus_tier'),
             'features': feats, 'flags': flags(' '.join(feats))}
        plans.append(e); plan_by_id[p['id']] = e
    comparison = []
    for f in D.get('dealfeatures') or []:
        row = {'feature': strip(f.get('feature')), 'tooltip': strip(f.get('tooltip')), 'by_tier': {}}
        for en in f.get('entries') or []:
            pl = plan_by_id.get(en.get('plan_id'))
            row['by_tier'][pl['name'] if pl else str(en.get('plan_id'))] = strip(en.get('entry'))
        comparison.append(row)
    # merge comparison values into plan features for per-tier limits
    for row in comparison:
        for pname, val in row['by_tier'].items():
            for pl in plans:
                if pl['name'] == pname and val:
                    pl.setdefault('limits', []).append(f"{row['feature']}: {val}")
    for pl in plans:
        pl['flags'] = flags(' '.join(pl['features'] + pl.get('limits', [])))
    terms = [t.get('text') or t.get('term') for t in (D.get('default_plan_terms') or [])]
    story_html = ''
    for pr in D.get('products') or []:
        st = pr.get('story') or {}
        story_html += ' '.join(str(st.get(k) or '') for k in ('header', 'subheader', 'value_prop', 'tldr_overview', 'snippet', 'html_body'))
        for im in st.get('images') or []:
            story_html += ' ' + str(im.get('content') or '')
    for om in D.get('overview_media') or []:
        c = str(om.get('content') or '')
        if c and c not in story_html:
            story_html += ' ' + c
    founder_posts = [strip(p.get('message'))[:3000] for p in ((D.get('founders') or {}).get('posts') or [])]
    faq_src = list(D.get('faqs') or [])
    coll_text = []
    for col in ((pp.get('fallbackData') or {}).get('collections') or []):
        jd = ((col or {}).get('data') or {}).get('json_data') or {}
        if not isinstance(jd, dict):
            continue
        for k in ('content', 'description'):
            if isinstance(jd.get(k), str):
                coll_text.append(strip(jd[k]))
        for f in jd.get('faqs') or []:
            if isinstance(f, dict):
                faq_src.append(f)
    story = strip(story_html)
    seenq = set(); faqs = []
    for f in faq_src:
        q = strip(f.get('question')); a = strip(f.get('answer'))[:1500]
        if q and q not in seenq:
            seenq.add(q); faqs.append({'q': q, 'a': a})
    questions = (pp.get('questions') or {}).get('comments') or []
    reviews = (pp.get('reviews') or {}).get('comments') or []
    attrs = {}
    for a in D.get('attributes') or []:
        vals = a.get('values')
        attrs[a.get('slug')] = [v.get('name') if isinstance(v, dict) else v for v in vals] if isinstance(vals, list) else vals
    all_text = ' '.join([story, ' '.join(founder_posts), ' '.join(coll_text), ' '.join(terms), ' '.join(f['q'] + ' ' + f['a'] for f in faqs),
                         ' '.join(' '.join(p['features'] + p.get('limits', [])) for p in plans),
                         ' '.join(strip(f.get('feature')) for f in D.get('features') or []),
                         ' '.join(strip(f.get('feature')) for f in D.get('common_features') or [])])
    dr = D.get('deal_review') or {}
    fd = (D.get('founders') or {}).get('data') or {}
    qd = [comment_digest(c, partner_ids) for c in questions]
    rd = [comment_digest(c, partner_ids) for c in reviews]
    out = {
        'slug': slug, 'url': f'{BASE}/products/{slug}/', 'http': http_code,
        'fetched_at': time.strftime('%Y-%m-%dT%H:%M:%S%z'),
        'name': D.get('public_name'), 'deal_id': D.get('id'),
        'price': D.get('price'), 'original_price': D.get('original_price'),
        'unique_plan_types': D.get('unique_plan_types'),
        'lifetime': any((p['plan_type'] or '').lower().startswith('lifetime') for p in plans),
        'time_limited_plans': [p['name'] for p in plans if p['interval'] or 'lifetime' not in (p['plan_type'] or '').lower()],
        'plans': plans, 'comparison_table': comparison,
        'plan_stack_count': D.get('plan_stack_count'), 'uses_codes': D.get('uses_codes'),
        'use_licensing': D.get('use_licensing'), 'is_licensing_v2': D.get('is_licensing_v2'),
        'is_plan_discount_allowed': D.get('is_plan_discount_allowed'),
        'refundable_days': D.get('refundable_days'), 'money_back_callout_type': D.get('money_back_callout_type'),
        'review_count': dr.get('review_count'), 'average_rating': dr.get('average_rating'),
        'rating_dist': {k[-7:-6]: v for k, v in dr.items() if k.startswith('review_count_') and 'tacos' in k},
        'question_count': (pp.get('questions') or {}).get('meta', {}).get('total'),
        'comment_count': (D.get('deal_comment') or {}).get('comment_count'),
        'dates': D.get('dates'), 'is_ending_soon': D.get('is_ending_soon'), 'stage_details': D.get('stage_details'),
        'has_ended': D.get('has_ended'), 'deal_status': D.get('deal_status'), 'browse_deal_status': D.get('browse_deal_status'),
        'is_marketplace': D.get('is_marketplace'), 'listing_type': D.get('listing_type'), 'is_free': D.get('is_free'),
        'current_purchases': D.get('current_purchases'), 'percent_claimed': D.get('percent_claimed'),
        'codes_remaining': D.get('codes_remaining'), 'shows_codes_remaining': D.get('shows_codes_remaining'),
        'participation': D.get('participation'),
        'product_url': D.get('product_url'), 'vendor': fd,
        'taxonomy': D.get('taxonomy'), 'attributes': attrs,
        'tags': sorted(set(sum([pr.get('internal_product_tags') or [] for pr in D.get('products') or []], []))),
        'terms': terms,
        'features': [strip(f.get('feature')) for f in D.get('features') or [] if strip(f.get('feature'))],
        'common_features': [strip(f.get('feature')) for f in D.get('common_features') or []],
        'faqs': faqs, 'top_questions': qd, 'top_reviews': rd,
        'reviews_summary': D.get('reviews_summary'),
        'story_text': story[:12000],
        'founder_posts': founder_posts,
        'overview_text': ' '.join(coll_text)[:6000],
        'flags_any_text': flags(all_text),
        'qa_red_flags': sorted(set(sum([q['red_flag_terms'] for q in qd], []))),
        'unanswered_top_questions': sum(1 for q in qd if not q['founder_replied']),
        'card_description': (strip(D.get('card_description')) or strip(((D.get('products') or [{}])[0].get('story') or {}).get('subheader')))[:300] or None,
    }
    tl = ' '.join(terms).lower()
    m = re.search(r'stack(?:ing)? up to (\d+)', tl) or re.search(r'up to (\d+) codes', tl)
    out['max_codes_terms'] = int(m.group(1)) if m else None
    m = re.search(r'redeem[^.]*within (\d+) days', tl) or re.search(r'activate[^.]*within (\d+) days', tl)
    out['redeem_within_days'] = int(m.group(1)) if m else None
    return out

def fetch_deal(slug, retries=3):
    url = f'{BASE}/products/{slug}/'
    last = None
    for i in range(retries):
        code, t = curl(url)
        d = next_data(t) if code == '200' else None
        if d and (d.get('props', {}).get('pageProps') or {}).get('deal'):
            try:
                return extract(slug, d['props']['pageProps'], code), None
            except Exception as ex:
                import traceback
                return None, 'extract error: ' + repr(ex) + ' ' + traceback.format_exc().splitlines()[-3]
        last = f'http {code}, len {len(t)}, next_data={"yes" if d else "no"}'
        time.sleep(2 + 3 * i)
    return None, last
