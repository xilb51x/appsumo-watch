#!/usr/bin/env python3
"""build_dossier.py - deterministic per-tool deep-dive dossier for AppSumo Watch (James t94u, Dec 3 2026: "our tools should build a document off the
appsumo page and the tools website and deep dive every aspect of the tool ... to get the information for you to ingest and use intelligence to score properly").
ZERO LLM tokens. Stdlib only (urllib/re/json/hashlib) + curl, reusing deal-db/asdeal.py (AppSumo __NEXT_DATA__ extractor), verify_api.py (vendor crawler + API
verdict) and score_v8_2.py (credit/runtime parsers, owned-stack gap, income streams, v8.2 verdict incl. verify_deal.auto_verify).

For every slug it writes <out>/<slug>.json (machine-readable, for the scorer/NCB/dashboard) and <out>/<slug>.md (plain-English, for review/Detail):
  1. what it is / does   - plain-English summary from the vendor's own card + headline + TL;DR, concrete capabilities, best-for, alternative-to, integrations
  2. tiers               - every tier: price, codes, limits; each limit classed recurring / one-time / expiring / delayed-unlock / unlimited / capacity
  3. API/MCP/webhooks    - verify_api.verify(): status, unlock tier + price, LTD access, exact source URL, every page checked; plus Zapier/Make/n8n mentions
  4. runtime + rights    - cloud / hybrid / browser_extension / local_only, white-label / agency / client-seat / resale signals, stacking + redeem terms
  5. vendor + proof      - review count, star distribution, AppSumo review summary, top praise + complaints, unanswered questions, red-flag terms,
                           founded/size/HQ, vendor domain age (RDAP), refund window, deal end date, regular SaaS price vs the LTD (payback months)
  6. fit                 - owned-stack overlap (capabilities.csv), passive-income streams, RTM ops fit, bots, v8.2 score + verdict + why
Cache: a dossier is rebuilt only when it is older than --ttl-days (30) or the deal fingerprint (plans/prices/features/FAQ/product_url) changed; --force rebuilds.
Fetch: AppSumo live page (asdeal.fetch_deal); falls back to the newest stored deal JSON. Vendor pages via verify_api.Fetcher, and --fallback-cmd
"<cmd> {url}" (Bright Data / Notte / headless; must print HTML to stdout) when a site blocks plain HTTP or serves a JS-only shell.
Never opens *product-list*.csv or .secrets; emails are redacted from the output.
Usage:
  build_dossier.py --slugs a,b,c [--out DIR] [--force] [--no-vendor] [--stored] [--fallback-cmd "notte-fetch {url}"] [--workers 3]
  build_dossier.py --from-csv catalog.csv [--verdict Buy,Test,Watch] [--max 50]
  build_dossier.py ... --write-gates-cache   (also persist the verified AI-key/plan-lock gate records the scorer reads)
Env: APPSUMO_GATES_CACHE, APPSUMO_ROOT (default /workspace/appsumo), APPSUMO_DOSSIER_DIR (default $APPSUMO_ROOT/v8/dossiers), APPSUMO_V8_DATE.
"""
import argparse, csv, datetime as dt, hashlib, json, os, re, subprocess, sys, urllib.parse
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
for p in (os.path.join(HERE, '..', 'deal-db'), os.path.join(os.environ.get('APPSUMO_ROOT', '/workspace/appsumo'), 'deal-db')):
    if os.path.exists(os.path.join(p, 'asdeal.py')): sys.path.insert(1, os.path.abspath(p)); break
import verify_api as V
import cost_lock_gates as G

A = os.environ.get('APPSUMO_ROOT', '/workspace/appsumo')
OUT = os.environ.get('APPSUMO_DOSSIER_DIR', f'{A}/v8/dossiers')
TTL_DAYS = 30
SCHEMA = 'dossier-v1'
I = re.I
EMAIL = re.compile(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}')
NOW = lambda: dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
ET = dt.timezone(dt.timedelta(hours=-5))
VENDOR_PATHS = ['/', '/pricing', '/features', '/integrations', '/docs', '/api', '/about', '/changelog', '/status']

def clean(x, n=None):
    s = re.sub(r'\s+', ' ', EMAIL.sub('[email redacted]', re.sub(r'<[^>]+>', ' ', str(x or '')))).strip().replace('\u2019', "'")
    return s[:n].rsplit(' ', 1)[0] + '...' if n and len(s) > n else s

# ---------------- 2. tiers ----------------
LIMIT_CLASS = [('delayed_unlock', re.compile(r'unlock\w*\s+(on|after)\s+day\s*\d+|\d{2}%\D{0,30}unlock', I)),
               ('expiring', re.compile(r'for \d+ (year|month)s?\b(?! \+ lifetime)|valid (for|within) \d+ days|(?<!not )(?<!never )(?<!n.t )\bexpires?\b|lifetime access: no', I)),
               ('one_time', re.compile(r'one[- ]time|lifetime (image |ai )?credits|do(es)? not (refill|renew|expire)|never expire|welcome credits|bonus credits', I)),
               ('recurring', re.compile(r'(per|/|a|each) ?month|monthly|/mo\b|per day|/day\b', I)),
               ('unlimited', re.compile(r'unlimited', I)),
               ('byok', re.compile(r'\bbyok\b|own (api )?keys?', I))]
def classify_limit(s):
    for k, rx in LIMIT_CLASS:
        if rx.search(s): return k
    return 'capacity' if re.search(r'\d', s) else 'feature'

def tiers(d):
    out = []
    for p in V.plans_of(d):
        lim = [clean(x) for x in (p.get('limits') or p.get('features') or [])]
        out.append(dict(name=p.get('name'), price=float(p.get('price') or 0), codes=p.get('codes'), plan_type=p.get('plan_type'),
                        interval=p.get('interval'), limits=[dict(text=x, kind=classify_limit(x)) for x in lim]))
    return out

# ---------------- 1. what it is ----------------
def what_it_is(d):
    ov = clean(d.get('overview_text') or d.get('story_text'))
    m = re.search(r'\bTL;DR\b', ov); head = ov[:m.start()] if m else ov[:300]
    head = re.sub(r'\s+(Hey|Hi|Hello),? Sumo-?lings.*$', '', head, flags=I).strip()
    tldr = []
    if m:
        rest = ov[m.end():]
        rest = re.split(r'\s(Hey|Hi|Hello),? Sumo-?lings|\sI built|\sWe built|\sMeet ', rest, maxsplit=1, flags=I)[0]
        tldr = [clean(x, 220) for x in re.split(r'\s-\s|\n-\s|^\s*-\s', rest) if len(x.strip()) > 12][:4]
    card = clean(d.get('card_description'))
    at = d.get('attributes') or {}
    summary = ' '.join(x for x in [card if card else '', clean(head, 260) if head and head.lower() not in card.lower() else ''] if x).strip()
    caps = list(dict.fromkeys(clean(x, 160) for x in (d.get('features') or []) if x and '{{' not in str(x) and len(str(x).split()) > 3))[:8]
    if len(caps) < 3:     # many listings keep capabilities in the tier table (features are only bare row labels like 'Locations')
        seen = set()
        for p in V.plans_of(d)[-1:]:
            for x in (p.get('limits') or []):
                k = clean(x).split(':')[0]
                if k and k.lower() not in seen and not re.search(r': (no|0|—|-)$', clean(x), I): seen.add(k.lower()); caps.append(clean(x, 120))
        caps = caps[:10]
    return dict(summary=summary or clean(ov, 300), tldr=tldr, capabilities=caps, best_for=sorted(set(at.get('best_for') or [])),
                alternative_to=sorted(set(at.get('alternative_to') or [])), integrations=sorted(set(at.get('integrations') or [])),
                category=' > '.join(x[0] for x in (at.get('group'), at.get('category'), at.get('subcategory')) if x), product_type=(at.get('product_type') or [''])[0],
                appsumo_review_summary=clean(d.get('reviews_summary'), 700))

# ---------------- 5. proof ----------------
def proof(d):
    rv = d.get('top_reviews') or []
    praise = [dict(stars=r.get('rating'), title=clean(r.get('title'), 90), text=clean(r.get('text'), 220)) for r in rv if (r.get('rating') or 0) >= 4][:3]
    gripe = [dict(stars=r.get('rating'), title=clean(r.get('title'), 90), text=clean(r.get('text'), 220)) for r in rv if r.get('rating') and r['rating'] <= 2][:3]
    qs = d.get('top_questions') or []
    founder_answers = [dict(q=clean(q.get('title') or q.get('text'), 140), a=clean(q.get('founder_reply'), 300)) for q in qs if q.get('founder_reply')][:4]
    dist = {k: int(v or 0) for k, v in (d.get('rating_dist') or {}).items()}
    n = int(d.get('review_count') or 0)
    return dict(review_count=n, average_rating=d.get('average_rating'), rating_dist=dist, low_star_share=round((dist.get('1', 0) + dist.get('2', 0)) / n, 3) if n else None,
                praise=praise, complaints=gripe, founder_answers=founder_answers, unanswered_top_questions=d.get('unanswered_top_questions'),
                qa_red_flags=d.get('qa_red_flags') or [], question_count=d.get('question_count'), current_purchases=d.get('current_purchases'))

def rdap_age(url, F):
    host = urllib.parse.urlparse(url or '').netloc
    if not host: return None
    dom = V.reg_domain(host)
    r = F.get(f'https://rdap.org/domain/{dom}')
    if r.get('code') != 200: return dict(domain=dom, registered=None, note=f"RDAP {r.get('code') or r.get('err')}")
    try: ev = json.loads(r['body']).get('events') or []
    except Exception: return dict(domain=dom, registered=None, note='RDAP not JSON')
    reg = next((e.get('eventDate') for e in ev if e.get('eventAction') == 'registration'), None)
    days = (dt.datetime.now(dt.timezone.utc) - dt.datetime.fromisoformat(reg.replace('Z', '+00:00'))).days if reg else None
    return dict(domain=dom, registered=reg[:10] if reg else None, age_days=days, source=f'https://rdap.org/domain/{dom}')

# ---------------- vendor site ----------------
PRICE_RX = re.compile(r'(?:\$|US\$|USD\s?|€|£)\s?(\d{1,4}(?:[.,]\d{1,2})?)\s*(?:/|per|a)\s*(mo|month|yr|year)\b', I)
HOOK_RX = {'zapier': re.compile(r'\bzapier\b', I), 'make': re.compile(r'\bmake\.com\b|\bintegromat\b', I), 'n8n': re.compile(r'\bn8n\b', I),
           'pabbly': re.compile(r'\bpabbly\b', I), 'webhooks': re.compile(r'\bwebhooks?\b', I), 'mcp': re.compile(r'\bmcp\b|model context protocol', I),
           'openapi': re.compile(r'openapi|swagger', I), 'white_label': re.compile(r'white[- ]?label', I)}
def vendor_pages(url, F):
    if not url: return [], {}
    u = urllib.parse.urlparse(url if '//' in (url or '') else 'https://' + (url or ''))
    host = u.netloc
    # Try https first, then http (stored deal JSON is sometimes http://; those hosts often 500).
    https_base, http_base = f'https://{host}', f'http://{host}'
    home = F.get(https_base + '/')
    base = https_base if home and home.get('code') == 200 else http_base
    pages, prices = [], []
    for pth in VENDOR_PATHS:
        r = home if (pth == '/' and base.startswith('https://') and home and home.get('code') == 200) else F.get(base + pth)
        body = r.get('body') or ''
        txt = V.strip_html(body); ok = r.get('code') == 200 and len(txt) > 300
        t = re.search(r'(?is)<title[^>]*>(.*?)</title>', body); md = re.search(r'(?is)<meta[^>]+name=["\']description["\'][^>]+content=["\']([^"\']+)', body)
        hs = [clean(h, 90) for h in re.findall(r'(?is)<h[12][^>]*>(.*?)</h[12]>', body)][:8]
        hits = {k: bool(rx.search(txt)) for k, rx in HOOK_RX.items()} if ok else {}
        pr = sorted({(float(a.replace(',', '.')), b.lower()[:2]) for a, b in PRICE_RX.findall(txt)})[:12] if ok else []
        if pth == '/pricing' or pr: prices += [dict(amount=a, per='month' if b == 'mo' else 'year', page=base + pth) for a, b in pr]
        pages.append(dict(url=base + pth, final=r.get('final'), code=r.get('code'), via=r.get('via', 'http'), ok=ok, thin=not ok and r.get('code') == 200,
                          title=clean(t.group(1), 120) if t else '', description=clean(md.group(1), 240) if md else '', headings=hs, signals=[k for k, v in hits.items() if v]))
    mo = [p['amount'] for p in prices if p['per'] == 'month' and p['amount'] > 0]
    return pages, dict(monthly_prices_seen=sorted(set(mo))[:10], cheapest_paid_monthly=min(mo) if mo else None, price_sources=sorted({p['page'] for p in prices})[:3])

# ---------------- 4. rights ----------------
RIGHTS = {'white_label': re.compile(r'white[- ]?label\w*', I), 'custom_domain': re.compile(r'custom domain|cname', I), 'client_accounts': re.compile(r'client (sub-?)?accounts?|sub-?accounts?|client portals?|client workspaces?', I),
          'agency': re.compile(r'\bagency\b', I), 'resale': re.compile(r'resell|resale|reseller', I), 'commercial_use': re.compile(r'commercial (use|rights|license)', I)}
def rights(d, tr):
    out = {}
    for k, rx in RIGHTS.items():
        first = None
        for i, t in enumerate(tr):
            if any(rx.search(l['text']) and not re.search(r':\s*(no|0|—|-)\s*$', l['text'], I) for l in t['limits']): first = t['name'] if first is None else first; break
        anywhere = bool(rx.search(' '.join([clean(d.get('story_text')), ' '.join(clean(q.get('a')) for q in d.get('faqs') or [])])))
        out[k] = dict(from_tier=first, mentioned=anywhere)
    return out

# ---------------- build ----------------
def deal_for(slug, stored=False):
    if not stored:
        try:
            import asdeal
            d, err = asdeal.fetch_deal(slug, retries=2)
            if d: d['slug'] = slug; d['_source'] = 'appsumo_live'; return d
        except Exception as e: err = repr(e)
    d = V.load_deal(slug)
    if d: d['_source'] = 'stored_deal_json'
    return d

_S = None
def scorer():
    global _S
    if _S is None:
        import score_v8_2 as S
        owned, _ = S.load_owned(); S.OWNED_SLUG = S.owned_slugs(); _S = (S, owned)
    return _S

def fit(d, today):
    S, owned = scorer()
    z = S.score(dict(d), None, owned, today, owned_slug=S.OWNED_SLUG)
    a = z['api']
    return z, dict(v8_verdict=z['v'], v8_score=z['q'], confidence=z['confidence'], primary_function=z['primary_function'], functions=z['functions'], tag_source=z['tag_src'],
                   owned_overlap=z['owned_overlap_primary'], owned_overlap_other=(sorted(z['owned_overlap_other']) if isinstance(z['owned_overlap_other'], dict) else list(z['owned_overlap_other']))[:6], gap=z['L']['GAP'],
                   income_streams=[dict(id=s[0], score=s[1], model=s[2]) for s in z['streams'][:4]], rtm_fit=z['rtm_fit'], opportunity=z['opportunity'],
                   recommended_tier=z['recommended_tier'], best_value_tier=z['best_value_tier'], best_resale_tier=z['best_resale_tier'], overpay=z['overpay'],
                   lenses={k: z['L'][k] for k in ('API', 'GAP', 'POTENTIAL', 'PRODUCE', 'PASSIVE', 'ECON', 'PROOF', 'RISK', 'BREADTH')}, why=z['why'],
                   runtime_model=z['runtime_model'], runtime_source=z['runtime_src'], credit_model=z['credit_model'], credit_note=z['credit_note'],
                   gates=z['gates'],
                   api_lens=dict(status=a['status'], score=a['score'], unlock_tier=a['tier'], unlock_price=a['tier_price'], ltd=a['ltd'], source=a['source'], basis=a['basis'], note=a['note']))

def build(slug, out_dir=OUT, F=None, force=False, vendor=True, stored=False, today=None):
    today = today or dt.date.fromisoformat(os.environ.get('APPSUMO_V8_DATE', dt.datetime.now(ET).date().isoformat()))
    d = deal_for(slug, stored)
    if not d or not d.get('plans'): return dict(slug=slug, ok=False, error='no AppSumo deal JSON with plans')
    fp = V.fingerprint(d); jp = os.path.join(out_dir, f'{slug}.json')
    old = V.read_json(jp, None)
    if old and not force and old.get('deal_fingerprint') == fp and old.get('schema') == SCHEMA:
        try:
            if (dt.datetime.now(dt.timezone.utc) - dt.datetime.strptime(old['built_at'], '%Y-%m-%dT%H:%M:%SZ').replace(tzinfo=dt.timezone.utc)).days <= TTL_DAYS:
                return dict(slug=slug, ok=True, cached=True, path=jp)
        except Exception: pass
    F = F or V.Fetcher()
    # Dec 4 2026 gates: crawl the vendor pricing/docs/FAQ pages for AI-key (BYOK) terms and feature/plan locks BEFORE scoring, so the verdict already reflects them
    gate_rec = None
    if vendor and d.get('product_url'):
        S0, owned0 = scorer()
        try:
            gate_pages = G.crawl_gate_pages(d.get('product_url'), F)
            gps = S0.plans_of(d); gate_rec = G.verify_from_pages(d, slug, gps, [dict(S0.kv(l) for l in (p.get('limits') or [])) for p in gps], gate_pages, today.isoformat())
            if gate_rec['ai_key_requirement'] != 'pending' and gate_rec['lock_basis'] != 'pending': S0.GATE_CACHE[slug] = gate_rec      # in-process only; --write-gates-cache persists it
        except Exception as e: gate_rec = dict(error=f'{type(e).__name__}: {str(e)[:160]}')
    tr = tiers(d); z, f = fit(d, today)
    api = V.verify(d, F) if vendor and d.get('product_url') else None
    pages, pricing = vendor_pages(d.get('product_url'), F) if vendor else ([], {})
    hooks = sorted({s for p in pages for s in p['signals']})
    entry = tr[0]['price'] if tr else None
    cheap = pricing.get('cheapest_paid_monthly')
    ds = d.get('dates') or {}
    dl, dl_txt = (scorer()[0].deadline(d))
    doc = dict(schema=SCHEMA, slug=slug, name=d.get('name'), built_at=NOW(), deal_fingerprint=fp, source=d.get('_source'), appsumo_url=d.get('url') or f'https://appsumo.com/products/{slug}/',
               vendor_url=d.get('product_url'), appsumo_fetched_at=d.get('fetched_at'),
               what_it_is=what_it_is(d), tiers=tr,
               credits=dict(model=f['credit_model'], note=f['credit_note'], recurring=[l['text'] for t in tr[:1] for l in t['limits'] if l['kind'] == 'recurring'],
                            one_time=[l['text'] for t in tr[:1] for l in t['limits'] if l['kind'] in ('one_time',)], expiring=[l['text'] for t in tr for l in t['limits'] if l['kind'] == 'expiring'][:4],
                            delayed_unlock=[l['text'] for t in tr for l in t['limits'] if l['kind'] == 'delayed_unlock'][:4]),
               api=dict(scorer_lens=f['api_lens'], vendor_crawl=None if not api else {k: api.get(k) for k in ('api_status', 'api_unlock_tier', 'api_tier_price', 'api_ltd_access', 'api_source', 'api_basis', 'api_note', 'api_conflict', 'retry_needed', 'retry_reason', 'api_pages_checked')},
                        automation_signals=hooks),
               runtime=dict(model=f['runtime_model'], source=f['runtime_source'], os=(d.get('attributes') or {}).get('os')),
               rights=rights(d, tr), terms=dict(refund_days=d.get('refundable_days'), redeem_within_days=d.get('redeem_within_days'), max_codes=d.get('max_codes_terms'),
                                                 terms=[clean(t, 200) for t in (d.get('terms') or [])][:8], deal_end=dl_txt, has_ended=d.get('has_ended'), deal_status=d.get('deal_status')),
               vendor=dict(appsumo_profile={k: (d.get('vendor') or {}).get(k) for k in ('founded_at', 'company_size', 'headquarters')}, stage=((d.get('vendor') or {}).get('product_stage') or {}).get('label'),
                           domain=rdap_age(d.get('product_url'), F) if vendor else None, pages=pages, regular_pricing=pricing,
                           ltd_payback_months=round(entry / cheap, 1) if entry and cheap else None),
               proof=proof(d), fit=f, gates=dict(result=f['gates'], vendor_crawl=gate_rec))
    doc['plain_english'] = render_md(doc)
    os.makedirs(out_dir, exist_ok=True)
    V.write_json(jp, doc)
    with open(os.path.join(out_dir, f'{slug}.md'), 'w') as fh: fh.write(doc['plain_english'])
    return dict(slug=slug, ok=True, cached=False, path=jp, verdict=f['v8_verdict'], api=(api or {}).get('api_status') or f['api_lens']['status'])

def money(x): return '' if x is None else (f'${x:,.0f}' if float(x).is_integer() else f'${x:,.2f}')
def render_md(x):
    w = x['what_it_is']; f = x['fit']; p = x['proof']; t = x['terms']; v = x['vendor']; a = x['api']
    L = [f"# {x['name']} - AppSumo Watch dossier", f"AppSumo: {x['appsumo_url']}  |  Vendor: {x['vendor_url'] or 'not listed'}  |  built {x['built_at']} UTC from {x['source']}", '',
         '## 1. What it is and does', w['summary'] or '(the listing has no description)']
    L += [f'- {b}' for b in w['tldr']]
    if w['capabilities']: L += ['', 'Concrete capabilities:'] + [f'- {c}' for c in w['capabilities']]
    for lab, k in (('Best for', 'best_for'), ('Alternative to', 'alternative_to'), ('Integrations (AppSumo)', 'integrations')):
        if w[k]: L.append(f"{lab}: {', '.join(w[k])}")
    if w['category']: L.append(f"Category: {w['category']} ({w['product_type'] or 'type not stated'})")
    L += ['', '## 2. Tiers and credits', '| Tier | Price | Limits |', '|---|---|---|']
    for tr in x['tiers']:
        L.append(f"| {tr['name']} | {money(tr['price'])}{' / ' + tr['interval'] if tr['interval'] else ''} | " + '; '.join(l['text'] + ('' if l['kind'] in ('capacity', 'feature') else f" [{l['kind']}]") for l in tr['limits'])[:600].replace('|', '/') + ' |')
    c = x['credits']; L.append(f"Credit model: **{c['model']}** - {c['note']}")
    for k in ('expiring', 'delayed_unlock'):
        if c[k]: L.append(f"WARNING {k.replace('_', ' ')}: " + '; '.join(c[k]))
    sl = a['scorer_lens']; vc = a['vendor_crawl'] or {}
    L += ['', '## 3. API / MCP / webhooks', f"Status: **{sl['status'] or 'pending'}** (score {sl['score']}/5), unlock tier {sl['unlock_tier'] or '-'} {money(sl['unlock_price'])}, LTD access {sl['ltd'] or '-'}; basis {sl['basis'] or '-'}",
          f"Source: {sl['source'] or '-'}", f"Note: {sl['note']}"]
    if vc: L.append(f"Fresh vendor crawl: {vc.get('api_status') or 'retry needed (' + str(vc.get('retry_reason')) + ')'} via {vc.get('api_source') or '-'}; pages checked: {len(vc.get('api_pages_checked') or [])}")
    if a['automation_signals']: L.append('Vendor site mentions: ' + ', '.join(a['automation_signals']))
    r = x['rights']
    L += ['', '## 4. Runtime and rights', f"Runtime: **{x['runtime']['model']}** ({x['runtime']['source']})",
          'Rights: ' + '; '.join(f"{k.replace('_', ' ')} " + (f"from {vv['from_tier']}" if vv['from_tier'] else 'mentioned' if vv['mentioned'] else 'no') for k, vv in r.items()),
          f"Terms: refund {t['refund_days']} days; redeem within {t['redeem_within_days'] or '-'} days; stack up to {t['max_codes'] or '-'} codes; {t['deal_end']}" + (' - DEAL ENDED' if t['has_ended'] else '')]
    L += ['', '## 5. Vendor health and buyer proof', f"Reviews: {p['review_count']} at {p['average_rating'] or '-'} stars; 1-2 star share {p['low_star_share'] if p['low_star_share'] is not None else '-'}; distribution {p['rating_dist']}",
          f"Vendor: founded {v['appsumo_profile'].get('founded_at') or '-'}, {v['appsumo_profile'].get('company_size') or '-'} staff, {v['appsumo_profile'].get('headquarters') or '-'}, stage {v['stage'] or '-'}"]
    dm = v.get('domain') or {}
    if dm: L.append(f"Domain {dm.get('domain')}: registered {dm.get('registered') or '-'}" + (f" ({dm['age_days'] // 365} y)" if dm.get('age_days') else '') + (f" - {dm['note']}" if dm.get('note') else ''))
    rp = v.get('regular_pricing') or {}
    if rp.get('cheapest_paid_monthly'): L.append(f"Lowest $/month figure found on vendor pages: {money(rp['cheapest_paid_monthly'])}/mo ({', '.join(rp['price_sources'])}; raw page extraction, check it is the comparable plan); LTD entry = ~{v['ltd_payback_months']} months of that")
    if w['appsumo_review_summary']: L.append(f"AppSumo review summary: {w['appsumo_review_summary']}")
    for lab, k in (('Praise', 'praise'), ('Complaints', 'complaints')):
        for it in p[k]: L.append(f"- {lab} ({it['stars']} stars) {it['title']}: {it['text']}")
    for it in p['founder_answers'][:3]: L.append(f"- Founder Q&A: {it['q']} -> {it['a']}")
    if p['qa_red_flags']: L.append('Q&A red-flag terms: ' + ', '.join(p['qa_red_flags'][:10]))
    L += ['', '## 6. Fit for James', f"v8.2: **{f['v8_verdict']}** {f['v8_score']} ({f['confidence']}); function {f['primary_function']} ({f['tag_source']}); all tags {', '.join(f['functions'][:6])}",
          f"Owned overlap: {', '.join(f['owned_overlap']) or 'none'} (GAP {f['gap']}/5)", 'Income streams: ' + ('; '.join(f"{s['id']} {s['score']}" for s in f['income_streams']) or 'none'),
          f"RTM ops fit: {f['rtm_fit']}; recommended tier {f['recommended_tier']}; best resale tier {f['best_resale_tier'] or '-'}", 'Why: ' + '; '.join(f['why'][:12])]
    L += render_gates(x['gates']['result'], x['gates'].get('vendor_crawl'))
    return '\n'.join(L) + '\n'

def render_gates(g, crawl=None):
    """Section 7: the three hard gates (AI key cost, feature/plan lock, owned overlap) in plain English."""
    ai = g['ai']; AIW = {'included': 'AI is included in the price (vendor credits or quota).', 'byok_required': 'BYOK ONLY: you must bring and pay for your own AI provider API key. No AI credits are included.',
                         'byok_optional': 'AI is included, and BYOK is only an option or covers one optional feature.', 'none_needed': 'No AI key needed.', 'pending': 'NOT RESOLVED YET (verify before any Buy/Test).'}
    L = ['', '## 7. Hidden costs & plan locks', f"Gate status: **{g['status']}**" + (f"; verdict capped at **{g['cap']}**" if g['cap'] else '; all three gates passed'), '',
         f"**AI key cost:** {AIW.get(ai['value'], ai['value'])}" + (f" Providers: {', '.join(ai['providers'])}." if ai.get('providers') else '') + ' (James pays Claude/ChatGPT/Grok subscriptions; none of them include API keys.)',
         f"- Evidence: {ai.get('quote') or '-'} ({ai.get('source') or '-'})"]
    if ai.get('note'): L.append(f"- Note: {ai['note']}")
    L += ['', '**Feature / plan locks** (key features that need a different plan or a higher tier):']
    if g['locks']:
        for l in g['locks']: L.append(f"- {l['feature']} [{l['kind']}{' core' if l['core'] else ''}]: {l['plan']}" + (f" (${l['price']:,.0f})" if l.get('price') else '') + f". Quote: {l['quote']} ({l['source']})")
    else: L.append('- none found (checked ' + (g.get('lock_source') or 'AppSumo page') + ')')
    ov = g['overlap']
    L += ['', f"**Overlap with owned tools:** {ov['level']}" + (f" - {', '.join(ov['tools'])}" if ov['tools'] else '') + (f". {ov['note']}" if ov.get('note') else '')]
    if g['usage_costs']: L += ['', '**Extra usage costs:**'] + [f'- {u}' for u in g['usage_costs']]
    if g['reasons']: L += ['', '**Why capped:** ' + ' | '.join(g['reasons'])]
    if g['flags']: L += ['', 'Flags: ' + ' | '.join(g['flags'])]
    if crawl and crawl.get('pages_checked'): L += ['', 'Vendor pages read: ' + ', '.join(crawl['pages_checked'][:8])]
    return L

def main(argv=None):
    global TTL_DAYS
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--slugs'); ap.add_argument('--from-csv'); ap.add_argument('--verdict'); ap.add_argument('--max', type=int, default=0)
    ap.add_argument('--out', default=OUT); ap.add_argument('--force', action='store_true'); ap.add_argument('--no-vendor', action='store_true'); ap.add_argument('--stored', action='store_true')
    ap.add_argument('--write-gates-cache', action='store_true', help='persist verified gate records to $APPSUMO_GATES_CACHE (default $APPSUMO_ROOT/v8/gates-verified-cache.json)'); ap.add_argument('--fallback-cmd'); ap.add_argument('--workers', type=int, default=3); ap.add_argument('--ttl-days', type=int, default=TTL_DAYS)
    a = ap.parse_args(argv)
    TTL_DAYS = a.ttl_days
    if a.slugs: slugs = [s.strip() for s in a.slugs.split(',') if s.strip()]
    elif a.from_csv:
        want = set((a.verdict or '').split(',')) - {''}
        slugs = [r['slug'] for r in csv.DictReader(open(a.from_csv)) if not want or r.get('v8_verdict') in want]
    else: ap.error('--slugs or --from-csv')
    if a.max: slugs = slugs[:a.max]
    scorer()       # load once before threads
    F = V.Fetcher(fallback_cmd=a.fallback_cmd)
    with ThreadPoolExecutor(max(1, a.workers)) as ex:
        def one(s):
            try: return build(s, a.out, F, a.force, not a.no_vendor, a.stored)
            except Exception as e: return dict(slug=s, ok=False, error=f'{type(e).__name__}: {str(e)[:160]}')
        res = list(ex.map(one, slugs))
    if a.write_gates_cache:
        S0 = scorer()[0]; path = os.environ.get('APPSUMO_GATES_CACHE', f'{A}/v8/gates-verified-cache.json')
        cache = V.read_json(path, {}) or {}
        for r in res:
            if r.get('ok') and not r.get('cached') and r.get('slug') in S0.GATE_CACHE: cache[r['slug']] = S0.GATE_CACHE[r['slug']]
        os.makedirs(os.path.dirname(path), exist_ok=True); V.write_json(path, cache)
    for r in res: print(json.dumps(r))
    return 0 if all(r.get('ok') for r in res) else 1

if __name__ == '__main__':
    sys.exit(main())
