#!/usr/bin/env python3
"""verify_api.py - deterministic API verifier for AppSumo Watch v8.2. ZERO LLM tokens: stdlib only (urllib, re, json, hashlib).
For every deal it resolves api_status to one of: api_and_mcp | api | mcp | webhook_only | no_api  (never 'unknown').
  1. vendor website  = the AppSumo deal JSON `product_url`.
  2. AppSumo side    = tier table rows (plan limits + comparison_table), features, FAQ, story, founder replies, terms: which kinds, from which tier, or excluded from the LTD.
  3. vendor side     = homepage, /pricing, /features, /integrations, /api, /developers, /docs, /developer, /api-docs, sitemap(s), nav links, docs./developers./developer./api. subdomains,
                       /openapi.json /swagger.json /.well-known/mcp.json  -> REST/GraphQL API, OpenAPI, MCP server, webhooks/Zapier/Make/n8n/Pabbly.
  4. merge           = LTD-confirmed kinds win; vendor-only kinds count with api_ltd_access = not_stated (score -1.0); AppSumo "paid add-on / not included" = excluded -> no_api.
                       no_api needs an ADEQUATE crawl (thick homepage + at least one more page) and says exactly which pages were checked.
  5. a transient fetch error, block, thin JS-only page or partial crawl is NOT published: the deal goes to the retry queue (retry_needed) for a Bright Data / headless fetch.
Cache (30-day TTL, invalidated when the deal fingerprint changes): JSON {records:{slug:{...}}}; queue: JSON list. NCB upsert: --emit-jsonl.
Usage:
  verify_api.py --slugs a,b,c                    verify these deals
  verify_api.py --from-csv catalog.csv --state pending [--max 100] [--workers 4]   (CSV has slug + api_verify_state columns written by score_v8_2.py)
  verify_api.py --all                            every deal in deal-db (TTL/fingerprint aware)
  common: --cache FILE --queue FILE --emit-jsonl FILE --force --fallback-cmd "bd-fetch {url}" --retry-queue (re-run the queue)
Env: APPSUMO_ROOT, APPSUMO_API_CACHE, APPSUMO_API_QUEUE, APPSUMO_PRICE_FACTOR.
"""
import argparse, csv, glob, hashlib, html, json, os, re, shlex, socket, ssl, subprocess, sys, tempfile, time, urllib.error, urllib.parse, urllib.request
import datetime as dt
from concurrent.futures import ThreadPoolExecutor, as_completed
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from api_scoring_v8_2 import STATUSES, BASE, LABEL, PRICE_FACTOR, TTL_DAYS, DEFAULT_CACHE, status_of, score_api

A = os.environ.get('APPSUMO_ROOT', '/workspace/appsumo')
QUEUE = os.environ.get('APPSUMO_API_QUEUE', f'{A}/v8/api-retry-queue.json')
UA = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36 AppSumoWatchApiVerifier/1.0'
I = re.I
NOW = lambda: dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

# ---------------- text helpers ----------------
def strip_html(h):
    h = re.sub(r'(?is)<(script|style|noscript|svg|template)\b.*?</\1>', ' ', h)
    h = re.sub(r'(?s)<!--.*?-->', ' ', h)
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h))).strip()
def sentences(t): return [s.strip() for s in re.split(r'(?<=[.!?;])\s+|\s\|\s|\s{2,}', t) if len(s.strip()) > 3]

BYOK = re.compile(r"(your|own|openai|gemini|claude|anthropic|google|provider'?s?|third[- ]party|llm|ai)\b.{0,14}api keys?|api keys? (from|of|for) (openai|google|anthropic|gemini|your)|bring your own|byok|wordpress rest api|\bapi usage\b|api[- ]based usage|api costs?", I)
API_RX = re.compile(r"\brest(ful)? api\b|\bpublic api\b|\bopen ?api\b|\bswagger\b|\bgraphql\b|\b(http|json) api\b|\bapi[- ]first\b|\bapi (access|documentation|docs|reference|endpoints?|keys?|key management)\b|\bdeveloper (api|portal|docs|documentation|platform)\b|\bintegrate\w* (with )?(our|the|via|through) (rest )?api\b|\b(our|the|an?) api (lets|allows|enables|gives|to (integrate|connect|build|automate|access|send|pull|push|create|retrieve|fetch))|\b(node|python|php|js|javascript|ruby|go|java) (sdk|client|library)\b|openai-compatible|curl [^ ]{0,60}https?://api\.", I)
MCP_RX = re.compile(r"model context protocol|\bmcp (server|endpoint|integration|support|connector|tools?|url)\b|\b(remote|hosted|our|official) mcp\b|\bmcp\b.{0,50}\b(claude|cursor|chatgpt|agents?|llm|ai|server)\b|\b(claude|cursor|chatgpt|agents?|ai)\b.{0,50}\bmcp\b", I)
MCP_CLIENT = re.compile(r"(custom|external|your( own)?|connect\w*( to)?|bring your own|third[- ]party) (\w+ ){0,2}mcp (integrations?|servers?|tools?|connections?)", I)
HOOK_RX = re.compile(r"\bwebhooks?\b|\bzapier\b|\bmake\.com\b|\bintegromat\b|\bn8n\b|\bpabbly\b|\bactivepieces\b|\bifttt\b|\bmake (integration|scenario|app)s?\b", I)
NEG_BEFORE = re.compile(r"(\bno|\bnot|\bwithout|n't|coming soon|planned|upcoming|roadmap|in development|waitlist|soon)\W+(\w+\W+){0,3}$", I)
NEG_AFTER = re.compile(r"^\W*(\w+\W+){0,5}(coming soon|planned|in development|on (the |our )?roadmap|not (yet )?(available|supported|included|offered)|unavailable|waitlist)", I)
EXCLUDED = re.compile(r"not included|isn'?t included|aren'?t included|paid add-?on|add-?on|separate (plan|subscription|pricing)|outside (of )?(the )?(deal|appsumo|lifetime)|not part of the (deal|appsumo)|enterprise (plan |tier )?only|only (on|in|with) (the )?(direct|enterprise|growth|scale)|not (available )?(on|in) (any )?appsumo", I)
THIRD = r"(woocommerce|shopify|wordpress|wp|google|gemini|openai|stripe|hubspot|slack|airtable|facebook|meta|pinterest|instagram|tiktok|youtube|linkedin|twitter|reddit|github|notion|amazon|aws|etsy|ebay|salesforce|mailchimp|twilio|paypal|quickbooks|xero|calendly|zoom|microsoft|azure|bing|yoast|rank ?math|shopware|magento|bigcommerce|wix|squarespace|ghost|medium|substack|klaviyo|brevo|sendgrid)"
OUTBOUND = re.compile(rf"\b{THIRD}['\u2019]?s?\b[^.]{{0,25}}\b(rest |graph |data |web )?apis?\b|\b(rest |graph |data )?apis? (of|from|for) (your |the )?{THIRD}|\bbyo\b|\bwith the rest api\b|rest api (accessible|enabled|connections?)|google apis?\b", I)
KEY3P = re.compile(rf"api[- ]keys?\b", I)
OWNED = re.compile(r"\b(our|we (offer|provide|have|expose|support)|public|developers?|programmatic\w*|your (own )?(apps?|code|scripts?|systems?|tools?|workflows?|integrations?)|api (access|keys?|docs|documentation|reference|endpoints?)|endpoints?|swagger|openapi|graphql|sdk|bearer|rest api (access|docs|available|for)|webhooks?|zapier|mcp)\b", I)
NEG_NEAR = re.compile(r"(does(n't| not)|do(n't| not)|is(n't| not)|are(n't| not)|will not|won't|cannot|can't|never) (currently |yet |presently |really )?(\w+ ){0,4}?(offer|provide|support|have|include|expose|available)\b|\bnot (currently|yet|available|offered)\b|\bno (public |general |open |rest )*(api|mcp|webhooks?)\b|\bnot currently\b", I)
KINDS = {'api': API_RX, 'mcp': MCP_RX, 'hook': HOOK_RX}
FIELD_KINDS = {'api': re.compile(r'\bapi\b|openai-compatible|\bendpoints?\b|graphql|swagger', I), 'mcp': re.compile(r'\bmcp\b|model context protocol', I), 'hook': HOOK_RX}

def kind_hits(text):
    """-> {kind: [(positive: bool, snippet)]}; windowed around each match (pages are flattened HTML, so 'sentences' can be huge); negation-aware, BYOK/client-side phrases ignored."""
    out = {k: [] for k in KINDS}
    for k, rx in KINDS.items():
        for m in rx.finditer(text):
            lo, hi = max(0, m.start() - 90), min(len(text), m.end() + 90); w = text[lo:hi]
            if k == 'hook' and re.search(THIRD + r"[^.]{0,45}webhooks?|\bpaddle\b[^.]{0,20}webhooks?|webhooks? (from|of|sent by|confirmation)", w, I) and not re.search(r'\b(our|your|outgoing|custom|zapier|make|n8n)\b', w, I): continue   # third-party inbound webhooks (Stripe/Paddle confirming a payment) are not a vendor webhook
            if k == 'api' and (BYOK.search(text[max(0, m.start() - 30):m.end() + 30]) or OUTBOUND.search(w) or not OWNED.search(w) or (KEY3P.search(w) and re.search(THIRD + r'|aistudio|anthropic|elevenlabs|replicate|\bmodel\b', w, I) and not re.search(r'\b(our|public|developers?|api access)\b', w, I))): continue   # third-party/outbound API mentions and BYOK keys are not an inbound API
            if k == 'mcp' and MCP_CLIENT.search(w): continue
            left = re.split(r'[.?!;|]', text[lo:m.start()])[-1]; right = re.split(r'[.?!;|]', text[m.end():hi])[0]; local = left + m.group(0) + right
            neg_near = bool(NEG_NEAR.search(local))
            neg = neg_near or bool(NEG_BEFORE.search(text[max(0, m.start() - 40):m.start()])) or bool(NEG_AFTER.search(text[m.end():m.end() + 80]))
            q = text[m.end():m.end() + 25].lstrip().startswith('?') or bool(re.search(r'\b(do|does|can|is|are|will)\b[^.?]{0,60}$', text[max(0, m.start() - 60):m.start()], I) and '?' in text[m.end():m.end() + 80])
            out[k].append((not (neg or q), '...' + re.sub(r'\s+', ' ', w).strip() + '...'))
            if len(out[k]) >= 6: break
    return out

# ---------------- fetching ----------------
class Fetcher:
    def __init__(self, fallback_cmd=None, timeout=12, delay=0.25):
        self.fallback_cmd, self.timeout, self.delay = fallback_cmd, timeout, delay
        self.ctx = ssl.create_default_context()
    def raw(self, url):
        time.sleep(self.delay)
        req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept': 'text/html,application/json;q=0.9,*/*;q=0.5', 'Accept-Language': 'en'})
        try:
            with urllib.request.urlopen(req, timeout=self.timeout, context=self.ctx) as r:
                body = r.read(1_500_000).decode(r.headers.get_content_charset() or 'utf-8', 'replace')
                return dict(url=url, final=r.geturl(), code=r.status, body=body, err=None)
        except urllib.error.HTTPError as e:
            return dict(url=url, final=url, code=e.code, body='', err=None if e.code in (404, 410) else f'http {e.code}')
        except Exception as e:
            return dict(url=url, final=url, code=0, body='', err=f'{type(e).__name__}: {str(e)[:80]}')
    def curl(self, url):
        # some WAFs drop urllib's TLS fingerprint (RemoteDisconnected); plain curl is stdlib-adjacent, deterministic and free
        try:
            p = subprocess.run(['curl', '-sL', '-m', str(self.timeout + 8), '-A', UA, '-H', 'Accept-Language: en', '-w', '\n%{http_code} %{url_effective}', url], capture_output=True, text=True, timeout=self.timeout + 15)
            body, _, tail = p.stdout.rpartition('\n'); code, _, final = tail.partition(' ')
            if p.returncode == 0 and code.isdigit() and int(code) < 400: return dict(url=url, final=final or url, code=int(code), body=body[:1_500_000], err=None, via='curl')
        except Exception: pass
        return None
    def get(self, url):
        r = self.raw(url)
        if r['code'] == 0 and r['err'] and 'timed out' not in r['err']:
            c = self.curl(url)
            if c: r = c
        blocked = r['err'] and (r['err'].startswith('http 4') or r['err'].startswith('http 5') or 'timed out' in r['err']) or (r['code'] == 200 and re.search(r'just a moment|attention required|enable javascript and cookies|checking your browser', r['body'][:3000], I) and len(strip_html(r['body'])) < 600)
        if r['code'] == 0 and r['err'] and not url.endswith('/') and '.' not in url.rsplit('/', 1)[-1]:
            r2 = self.raw(url + '/')                            # some hosts drop the bare path but serve the trailing-slash form
            if r2['code'] == 0:
                r2 = self.curl(url + '/') or r2
            if r2['code'] == 200: r = r2
        if blocked and self.fallback_cmd:                      # Bright Data / headless hook: command prints HTML to stdout
            try:
                p = subprocess.run([a.replace('{url}', url) for a in shlex.split(self.fallback_cmd)], capture_output=True, text=True, timeout=120)
                if p.returncode == 0 and len(p.stdout) > 200: return dict(url=url, final=url, code=200, body=p.stdout, err=None, via='fallback')
            except Exception as e: r['err'] = (r['err'] or '') + f' | fallback {type(e).__name__}'
        return r

def reg_domain(host):
    h = host.lower().split(':')[0]
    if h.startswith('www.'): h = h[4:]
    p = h.split('.')
    return '.'.join(p[-3:]) if len(p) >= 3 and p[-2] in ('co', 'com', 'org', 'net', 'gov', 'ac') and len(p[-1]) == 2 else '.'.join(p[-2:])
def resolves(host):
    try: socket.getaddrinfo(host, 443, proto=socket.IPPROTO_TCP); return True
    except Exception: return False

PATHS = ['/pricing', '/features', '/integrations', '/api', '/developers', '/developer', '/docs', '/api-docs', '/documentation', '/api-reference', '/webhooks', '/mcp']
PROBES = ['/openapi.json', '/swagger.json', '/api/openapi.json', '/.well-known/mcp.json', '/.well-known/mcp']
NAV_RX = re.compile(r'\b(api|developers?|docs?|documentation|integrations?|webhooks?|mcp|automation|zapier|reference|pricing|features)\b', I)
SITEMAP_RX = re.compile(r'/(api|developers?|docs?|documentation|integrations?|webhooks?|mcp|zapier|reference)\b', I)
DOC_WORDS = re.compile(r'endpoint|authentication|authorization|bearer|api key|curl |request|response|rate limit|webhook|openapi|swagger|graphql|sdk', I)

def crawl_vendor(url, F, max_pages=16):
    """-> dict(pages=[{url,ok,thin,kinds}], evidence={kind:[(strength,url,snippet)]}, ok_pages, home_ok, errors, notes)"""
    pu = urllib.parse.urlparse(url if '//' in url else 'https://' + url)
    base = f'{pu.scheme or "https"}://{pu.netloc}'; reg = reg_domain(pu.netloc)
    res = dict(pages=[], evidence={k: [] for k in KINDS}, errors=[], home_ok=False, home_thin=False, ok_extra=0, home_links=0)
    seen = set()
    def norm(u): return u.rstrip('/').split('#')[0]
    def visit(u, strong_path=False, label=''):
        if norm(u) in seen or len(seen) >= max_pages: return None
        seen.add(norm(u)); r = F.get(u)
        txt = strip_html(r['body']) if r['body'] else ''
        ok = r['code'] == 200 and not r['err']
        rec = dict(url=r['final'] if ok else u, code=r['code'], ok=ok, thin=ok and len(txt) < 300, err=r['err'])
        res['pages'].append(rec)
        if r['err']: res['errors'].append(f"{u}: {r['err']}")
        if ok and not rec['thin']:
            hits = kind_hits(txt)
            docsy = bool(DOC_WORDS.search(txt[:6000])) and (strong_path or re.search(r'/(api|developers?|docs?|api-docs|api-reference|documentation|webhooks|mcp)(/|$)|^https?://(docs|developers?|api)\.', r['final'], I))
            for k, hs in hits.items():
                pos = [s for p, s in hs if p]
                if pos:
                    strength = 'strong' if (docsy and k in ('api', 'mcp', 'hook')) else 'page'
                    res['evidence'][k].append((strength, rec['url'], pos[0]))
            if strong_path and re.search(r'/(api|developers?|api-docs|api-reference|webhooks)(/|$)|^https?://(developers?|api)\.', r['final'], I) and DOC_WORDS.search(txt[:6000]) and not res['evidence']['api'] and re.search(r'\bapi\b', txt, I):
                res['evidence']['api'].append(('strong', rec['url'], 'dedicated API/developer page'))
        return r, txt, ok
    h = visit(base + '/')
    if not h or not h[2]:
        h = visit(base.replace('https://', 'https://www.') + '/') if not pu.netloc.startswith('www.') else (h or None)
    if not h or not h[2]: res['notes'] = 'homepage not fetchable'; return res
    r, txt, ok = h; res['home_ok'] = True; res['home_thin'] = len(txt) < 300
    # nav links from the homepage (same registrable domain or docs/dev/api subdomains)
    links = []
    for m in re.finditer(r'(?is)<a\b[^>]*href=["\']([^"\'#]+)["\'][^>]*>(.*?)</a>', r['body']):
        href = urllib.parse.urljoin(r['final'], html.unescape(m.group(1))); lab = strip_html(m.group(2))[:60]
        hp = urllib.parse.urlparse(href)
        if hp.scheme not in ('http', 'https') or reg_domain(hp.netloc) != reg: continue
        if NAV_RX.search(lab) or NAV_RX.search(hp.path): links.append(href.split('#')[0])
    res['home_links'] = len(links)
    # anchor text that IS an api/dev link on the homepage = strong marker
    for m in re.finditer(r'(?is)<a\b[^>]*href=["\']([^"\'#]+)["\'][^>]*>(.*?)</a>', r['body']):
        lab = strip_html(m.group(2))
        if re.fullmatch(r'(api|api docs|api documentation|api reference|developers?|developer docs|developer portal)', lab, I):
            res['evidence']['api'].append(('nav', urllib.parse.urljoin(r['final'], m.group(1)), f'homepage nav link "{lab}"'))
    for p in PATHS: visit(base + p, strong_path=True)
    for l in list(dict.fromkeys(links))[:6]: visit(l)
    sm = F.get(base + '/sitemap.xml')
    if sm['code'] == 200 and '<loc>' in sm['body']:
        locs = [u for u in re.findall(r'<loc>\s*([^<\s]+)\s*</loc>', sm['body']) if SITEMAP_RX.search(urllib.parse.urlparse(u).path) and reg_domain(urllib.parse.urlparse(u).netloc) == reg]
        for u in locs[:3]: visit(u, strong_path=True)
    for sub in ('docs', 'developers', 'developer', 'api'):
        host = f'{sub}.{reg}'
        if resolves(host): visit(f'https://{host}/', strong_path=True)
    for pr in PROBES:
        r2 = F.get(base + pr)
        if r2['code'] == 200 and r2['body'][:2000]:
            b = r2['body'].lstrip()
            if pr.endswith('mcp.json') or pr.endswith('/mcp'):
                if b[:1] in '{[' and re.search(r'mcp|server|tools', b[:3000], I): res['evidence']['mcp'].append(('strong', base + pr, f'{pr} present'))
            elif b[:1] == '{' and re.search(r'"(openapi|swagger)"\s*:', b[:500]): res['evidence']['api'].append(('strong', base + pr, f'OpenAPI document at {pr}'))
    res['ok_extra'] = sum(1 for p in res['pages'][1:] if p['ok'] and not p['thin'])
    return res

# ---------------- AppSumo side ----------------
def plans_of(d):
    return sorted([p for p in d.get('plans') or [] if p.get('is_active', True)], key=lambda p: (float(p.get('price') or 0), p.get('tier') or 0))
def kv(l):
    m = re.match(r'\s*(.+?):\s*(.+)$', str(l)); return (m.group(1).strip(), m.group(2).strip()) if m else (str(l).strip(), 'Yes')
def yes(v): return not re.match(r'^(no|n/?a|none|0|-|—|coming soon|soon)\b', str(v).strip(), I)
def appsumo_text(d):
    p = [d.get('name'), d.get('card_description'), d.get('overview_text'), d.get('story_text'), ' ; '.join(map(str, d.get('features') or [])), ' ; '.join(map(str, d.get('terms') or []))]
    p += [f"{q.get('q')} {q.get('a')}" for q in d.get('faqs') or []] + [str(q.get('founder_reply') or '') for q in d.get('top_questions') or []] + list(map(str, d.get('founder_posts') or []))
    for pl in d.get('plans') or []: p += list(map(str, pl.get('features') or [])) + list(map(str, pl.get('limits') or []))
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', ' ; '.join(str(x) for x in p if x)))
def appsumo_signals(d):
    """-> kinds {kind: dict(idx, where, snippet)}, excluded set, explicit_no bool"""
    ps = plans_of(d); rows = [dict(kv(l) for l in (p.get('limits') or [])) for p in ps]
    byname = {p['name']: i for i, p in enumerate(ps)}
    for r in d.get('comparison_table') or []:
        for k, v in (r.get('by_tier') or {}).items():
            if k in byname: rows[byname[k]].setdefault(re.sub(r'\s+', ' ', str(r['feature'])), re.sub(r'\s+', ' ', str(v)))
    found = {}
    for i, r in enumerate(rows):
        for f, v in r.items():
            if BYOK.search(f) or (MCP_RX.search(f) and MCP_CLIENT.search(f)) or MCP_CLIENT.search(f): continue
            for k, rx in FIELD_KINDS.items():           # tier-table feature NAMES ("MCP Access", "Neuron API", "Zapier integration"), not prose
                if rx.search(f) and yes(v) and k not in found: found[k] = dict(idx=i, where='tier_table', snippet=f'{f}: {v}')
    txt = appsumo_text(d); hits = kind_hits(txt); excluded = set(); explicit_no = False
    for k, hs in hits.items():
        pos = [s for p, s in hs if p]; neg = [s for p, s in hs if not p]
        for s in pos + neg:
            if EXCLUDED.search(s) and re.search(r'appsumo|lifetime|\bltd\b|deal|tier|plan|code', s, I): excluded.add(k)
        if pos and k not in found and k not in excluded: found[k] = dict(idx=0, where='text', snippet=pos[0])
        if neg and not pos and k not in found: explicit_no = True
    if not found and re.search(r"(we|it|there is|there's) (does(n't| not)|do(n't| not)|has|have) (currently )?(no|not (have|offer|provide))[^.]{0,30}\b(public )?api|no public api|not offer a public api", txt, I): explicit_no = True
    return found, excluded, explicit_no, ps

def fingerprint(d):
    ps = plans_of(d)
    blob = json.dumps([d.get('product_url'), [(p.get('name'), p.get('price')) for p in ps], d.get('features'), [(q.get('q'), q.get('a')) for q in d.get('faqs') or []], d.get('comparison_table')], sort_keys=True, default=str)
    return hashlib.sha1(blob.encode()).hexdigest()[:16]

# ---------------- verification ----------------
def verify(d, F):
    slug = d['slug']; ps = plans_of(d); prices = [float(p.get('price') or 0) for p in ps] or [1.0]
    appsumo_url = d.get('url') or f'https://appsumo.com/products/{slug}/'
    vurl = d.get('product_url')
    rec = dict(slug=slug, api_fingerprint=fingerprint(d), api_verified_at=NOW(), ttl_days=TTL_DAYS, vendor_url=vurl, appsumo_url=appsumo_url, retry_needed=False)
    found, excluded, explicit_no, ps = appsumo_signals(d)
    crawl = crawl_vendor(vurl, F) if vurl else dict(pages=[], evidence={k: [] for k in KINDS}, errors=['no product_url'], home_ok=False, home_thin=False, ok_extra=0, home_links=0)
    rec['api_pages_checked'] = [f"{p['url']} [{p['code'] or p['err']}]" for p in crawl['pages']]
    vend = {k: sorted(v, key=lambda e: {'strong': 0, 'nav': 1, 'page': 2}[e[0]])[0] for k, v in crawl['evidence'].items() if v}
    adequate = crawl['home_ok'] and not crawl['home_thin'] and (crawl['ok_extra'] >= 1 or crawl['home_links'] == 0)
    conf_kinds = {k for k in found if k not in excluded}
    vend_kinds = {k for k in vend if k not in excluded}
    if not conf_kinds and not vend_kinds and not adequate:
        # nothing found anywhere AND the vendor site could not be read properly -> cannot say "no_api" honestly
        why = 'homepage not fetchable' if not crawl['home_ok'] else 'homepage text too thin (JS-only page)' if crawl['home_thin'] else 'only the homepage could be read'
        rec.update(retry_needed=True, retry_reason=why, errors=crawl['errors'][:5]); return rec
    if conf_kinds:                                   # LTD-confirmed on the AppSumo page
        status = status_of({'api' if k == 'api' else k for k in conf_kinds}); ltd = 'confirmed'
        # unlock tier = lowest tier that reaches the shown status (needs every kind of that status)
        need = {'api_and_mcp': {'api', 'mcp'}, 'api': {'api'}, 'mcp': {'mcp'}, 'webhook_only': {'hook'}}[status]
        idx = max(found[k]['idx'] for k in need)
        ev = found[sorted(need)[0]]; src = appsumo_url; basis = 'appsumo_' + ev['where']
        note = f"{LABEL[status]} {'on every plan' if idx == 0 else 'from ' + ps[idx]['name']} per AppSumo page: \"{ev['snippet'][:110]}\""
        extra = [k for k in vend_kinds if k not in conf_kinds]
        if extra: note += f"; vendor site also shows {'/'.join(sorted(extra))} ({vend[extra[0]][1]}), LTD inclusion not stated"
    elif vend_kinds:                                 # vendor has it, AppSumo page does not say the LTD includes it
        status = status_of(vend_kinds); ltd = 'not_stated'; idx = 0
        k0 = sorted(vend_kinds, key=lambda k: {'strong': 0, 'nav': 1, 'page': 2}[vend[k][0]])[0]; ev = vend[k0]
        src = ev[1]; basis = 'vendor_docs' if ev[0] == 'strong' else 'vendor_site'
        note = f"{LABEL[status]} on vendor site ({ev[2][:100]}); AppSumo page does not state the LTD includes it"
    else:                                            # adequate crawl, nothing: definitive no_api (basis = absence)
        status = 'no_api'; ltd = 'excluded' if excluded else 'confirmed'; idx = 0; src = vurl or appsumo_url; basis = 'absence_after_crawl'
        okp = [p['url'] for p in crawl['pages'] if p['ok'] and not p['thin']]
        note = ('AppSumo page says API/MCP/webhooks are not part of the deal and ' if excluded else '') + f"No API/MCP/webhook found on AppSumo page or vendor site ({len(okp)} pages read: {', '.join(urllib.parse.urlparse(u).path or '/' for u in okp[:6])})"
    conflict = bool(explicit_no and status != 'no_api')
    rec.update(api_status=status, api_ltd_access=ltd, api_basis=basis, api_source=src, api_unlock_idx=idx,
               api_unlock_tier=ps[idx]['name'] if ps and status != 'no_api' else None,
               api_tier_price=round(prices[idx] * PRICE_FACTOR, 2) if ps and status != 'no_api' else None,
               api_note=note[:240], api_conflict=conflict, bot_usable=True)
    rec['api_score'] = score_api(status, idx, prices, ltd, True, False, conflict)
    return rec

# ---------------- io ----------------
def load_deal(slug):
    c = glob.glob(f'{A}/deal-db/raw/{slug}.json') + glob.glob(f'{A}/deal-db/new/*/{slug}.json') + glob.glob(f'{A}/cart-audit-2026-12-01/live-{slug}.json') + glob.glob(f'{A}/v8/verify-top10-2026-12-01/{slug}.json')
    best = None
    for p in c:
        try: d = json.load(open(p))
        except Exception: continue
        if not d.get('plans'): continue
        k = (str(d.get('fetched_at') or ''), os.path.getmtime(p))
        if best is None or k > best[0]: best = (k, d)
    if not best: return None
    d = best[1]; d['slug'] = slug; return d
def all_slugs():
    return sorted({os.path.basename(p)[:-5] for p in glob.glob(f'{A}/deal-db/raw/*.json') + glob.glob(f'{A}/deal-db/new/*/*.json')})
def read_json(p, dflt):
    try: return json.load(open(p))
    except Exception: return dflt
def write_json(p, obj):
    os.makedirs(os.path.dirname(os.path.abspath(p)), exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=os.path.dirname(os.path.abspath(p))); os.close(fd)
    with open(tmp, 'w') as f: json.dump(obj, f, indent=1, sort_keys=True)
    os.replace(tmp, p)
def fresh(rec, fp, today=None):
    try: age = ((today or dt.datetime.now(dt.timezone.utc)) - dt.datetime.strptime(rec['api_verified_at'], '%Y-%m-%dT%H:%M:%SZ').replace(tzinfo=dt.timezone.utc)).days
    except Exception: return False
    return rec.get('api_status') in STATUSES and age <= rec.get('ttl_days', TTL_DAYS) and rec.get('api_fingerprint') == fp

try:
    from overrides_api_v8_2 import API_OVR as OVERRIDDEN      # hand-verified slugs never sit in the retry queue
except Exception: OVERRIDDEN = {}

def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--slugs'); ap.add_argument('--from-csv'); ap.add_argument('--state', default='pending'); ap.add_argument('--all', action='store_true'); ap.add_argument('--retry-queue', action='store_true')
    ap.add_argument('--cache', default=DEFAULT_CACHE); ap.add_argument('--queue', default=QUEUE); ap.add_argument('--emit-jsonl'); ap.add_argument('--force', action='store_true'); ap.add_argument('--shard', help='i/n: take every n-th slug starting at i (GitHub Actions matrix)')
    ap.add_argument('--fallback-cmd'); ap.add_argument('--workers', type=int, default=4); ap.add_argument('--max', type=int, default=0)
    a = ap.parse_args(argv)
    if a.slugs: slugs = [s.strip() for s in a.slugs.split(',') if s.strip()]
    elif a.from_csv: slugs = [r['slug'] for r in csv.DictReader(open(a.from_csv)) if r.get('api_verify_state', 'pending') == a.state or not r.get('api_status')]
    elif a.retry_queue: slugs = [q['slug'] for q in read_json(a.queue, [])]
    elif a.all: slugs = all_slugs()
    else: ap.error('give --slugs, --from-csv, --retry-queue or --all')
    try:
        from overrides_api_v8_2 import API_OVR          # hand-verified overrides win in the scorer: do not re-crawl them unless --force or named explicitly
        if not a.slugs and not a.force: slugs = [x for x in slugs if x not in API_OVR]
    except Exception: pass
    if a.shard:
        i_, n_ = map(int, a.shard.split('/')); slugs = sorted(slugs)[i_::n_]
    if a.max: slugs = slugs[:a.max]
    cache = read_json(a.cache, {}); recs = cache.get('records', {}) if isinstance(cache, dict) else {}
    queue = {q['slug']: q for q in read_json(a.queue, [])}
    F = Fetcher(a.fallback_cmd); out = []
    def work(s):
        d = load_deal(s)
        if not d: return s, None, 'no deal json'
        fp = fingerprint(d)
        if not a.force and s in recs and fresh(recs[s], fp): return s, recs[s], 'cached'
        return s, verify(d, F), 'verified'
    with ThreadPoolExecutor(max_workers=max(1, a.workers)) as ex:
        for fu in as_completed([ex.submit(work, s) for s in slugs]):
            try: s, rec, how = fu.result()
            except Exception as e: print(f'ERROR {e}', file=sys.stderr); continue
            if rec is None: print(f'{s:40} SKIP {how}'); continue
            if rec.get('retry_needed') and s in OVERRIDDEN:
                queue.pop(s, None); print(f"{s:40} RESOLVED_BY_OVERRIDE (hand-verified in overrides_api_v8_2.py; crawl said: {rec['retry_reason']})"); continue
            if rec.get('retry_needed'):
                q = queue.get(s, dict(slug=s, attempts=0, first_seen=NOW())); q.update(attempts=q['attempts'] + 1, last_try=NOW(), reason=rec['retry_reason'], errors=rec.get('errors', []),
                    next_try=(dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=24)).strftime('%Y-%m-%dT%H:%M:%SZ'), vendor_url=rec.get('vendor_url')); queue[s] = q
                print(f"{s:40} RETRY_NEEDED ({rec['retry_reason']})")
            else:
                recs[s] = rec; queue.pop(s, None); out.append(rec)
                print(f"{s:40} {rec['api_status']:13} {rec['api_score']:>4}  {str(rec['api_unlock_tier'])[:22]:22} {rec['api_ltd_access']:10} {how:8} {rec['api_source'][:70]}")
    write_json(a.cache, dict(schema='api-verified/1', ttl_days=TTL_DAYS, updated_at=NOW(), records=recs)); write_json(a.queue, sorted(queue.values(), key=lambda q: q['slug']))
    if a.emit_jsonl:
        with open(a.emit_jsonl, 'w') as f:
            for r in out: f.write(json.dumps({k: r.get(k) for k in ('slug', 'api_status', 'api_score', 'api_unlock_tier', 'api_tier_price', 'api_note', 'api_source', 'api_verified_at', 'api_ltd_access', 'api_basis', 'api_fingerprint')}) + '\n')
    print(f'done: {len(out)} verified/cached, {sum(1 for s in slugs if s in queue)} in retry queue')
    return 0
if __name__ == '__main__': sys.exit(main())
