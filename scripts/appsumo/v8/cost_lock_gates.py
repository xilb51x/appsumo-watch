"""cost_lock_gates.py - three HARD gates for AppSumo Watch v8.2 deal scoring (James, Dec 4 2026, after the Structura refund).

Deterministic, stdlib only, ZERO LLM tokens. A deal cannot be Buy or Test unless it passes all three gates:

  1. AI KEY COST   (`ai_key_requirement`): does the tool need a separately billed AI API key (BYOK) or a pay-per-use AI credit purchase that the
                   lifetime deal does not include?  Values: included | byok_required | byok_optional | none_needed  (+ `ai_key_providers`).
                   James pays for Claude, ChatGPT and Grok CONSUMER subscriptions; none of them includes an API key, and he has no paid API keys
                   (OWNED_AI_KEYS is empty), so BYOK is a hidden recurring cost.
  2. PLAN LOCK     (`feature_plan_lock`): are key features (API, MCP, webhooks, assistants/agents, integrations/automation) locked to a DIFFERENT plan than
                   the lifetime deal (Cloud / SaaS / Enterprise / paid add-on / not listed in the LTD)?  Each lock carries a source URL and a quote.
                   kind = other_plan (hard) | not_in_ltd (hard when core) | ltd_tier (only the higher LTD tiers; informational, the tier math handles price)
                   | not_live (in development / coming soon; flag only).
  3. OVERLAP       (`overlap`): does it duplicate tools James already owns (capabilities.csv)? Names the specific owned tools.

Resolution order (same idea as the API lens, never "unknown"): hand-verified override (overrides_gates_v8_2.GATE_OVR; source URL + date)
-> verified cache written by build_dossier.py / verify_gates() (AppSumo page + vendor pricing/docs crawl) -> definitive AppSumo-page evidence
-> `pending` (capped at Watch, queued for verify_gates). A `pending` gate is never a free pass.

apply_gates() turns the resolved gates into a verdict ceiling:
  BYOK required, no included credits       -> Watch (score capped at 69.9); Skip when the tool has no value beyond the AI output
                                              (POTENTIAL < 3, or GAP < 3 = owned tools already do the job, or heavy overlap)
  core feature locked to another plan      -> Watch
  heavy overlap and not clearly better     -> Watch; heavy overlap + BYOK -> Skip
  any gate pending                         -> Watch
"""
import csv, os, re, urllib.parse

I = re.I
GATE_VERSION = 'gates-v1'
AI_KEY_VALUES = ('included', 'byok_required', 'byok_optional', 'none_needed')
LOCK_KINDS = ('other_plan', 'not_in_ltd', 'ltd_tier', 'not_live')
OVERLAP_LEVELS = ('none', 'light', 'partial', 'heavy')
# James has Claude / ChatGPT / Grok consumer subscriptions only: none includes API access. Env override lists providers he really has a PAID key for.
OWNED_AI_KEYS = frozenset(x.strip().lower() for x in os.environ.get('APPSUMO_OWNED_AI_KEYS', '').split(',') if x.strip())

PROVIDERS = {'openai': r'openai|\bgpt[- ]?\d|chatgpt', 'anthropic': r'anthropic|\bclaude\b', 'gemini': r'\bgemini\b|google ai studio|vertex', 'xai': r'\bgrok\b|\bxai\b|x\.ai',
             'mistral': r'\bmistral\b', 'deepseek': r'deepseek', 'openrouter': r'openrouter', 'perplexity': r'perplexity'}
PROVIDER_RX = {k: re.compile(v, I) for k, v in PROVIDERS.items()}
AI_RX = re.compile(r'\bA\.?I\b|\bGPT|\bLLMs?\b|openai|anthropic|claude|gemini|chatgpt|generative|machine learning|copilot|ai-powered|\bagents?\b', I)
BYOK_ANY = re.compile(r'\bbyok\b|bring[- ]your[- ]own[- ](?:[a-z]+[- ]){0,2}keys?|\byour own (?:[a-z]+ ){0,3}(?:api )?keys?\b|(?:with|using|use) your (?:own )?(?:[a-z]+ )?api keys?\b|'
                      r'api keys? from (?:openai|google|anthropic|gemini|claude)|(?:openai|anthropic|claude|gemini|chatgpt)\b[^.;]{0,60}\bkeys?\b', I)
BYOK_NEG = re.compile(r"byok (?:is )?not included|no byok|byok[^.;]{0,30}add-?on|\$\d+ add-?on|without (?:your own )?(?:an? )?api keys?|no (?:api )?keys? (?:needed|required)|don'?t need (?:an? )?(?:api )?key|not needed", I)
BYOK_REQ = re.compile(r"(?:\bneeds?\b|require[sd]?|must (?:have|bring|connect|supply)|only (?:works|runs) with|you (?:supply|provide))[^.;]{0,80}\bkey\b|byok[- ](?:only|required)|"
                      r"pay (?:the |your )?(?:ai |llm )?provider directly|(?:plan|deal|tier|license|lifetime)[^.;]{0,30} is (?:byok|bring[- ]your[- ]own)|billed by your (?:ai )?provider|"
                      r"uses? your own (?:openai|ai|llm|api|claude|gemini)[^.;]{0,20}key|\bwith your own (?:ai |openai |api )?key\b", I)
INCLUDED_AI = re.compile(r"\bAI\b[^.;|]{0,50}\b(?:included|unlimited|no (?:extra|additional) (?:cost|charge))|\b(?:included|unlimited)\b[^.;|]{0,30}\bAI\b|no (?:separate |extra |additional )?AI credits?|"
                         r"\bcredits?\b[^.;|]{0,40}(?:per month|monthly|/mo\b|a month)|\d[\d,]*\s*(?:ai )?credits?\s*(?:per|a|/)\s*mo|monthly (?:ai )?credits?|\bAI\b[^;|:]{0,40}:\s*(?:yes|unlimited|included|\d)", I)
PAYG_RX = re.compile(r"pay[- ]as[- ]you[- ]go|pay[- ]per[- ](?:use|campaign|message|generation)|usage[- ]based|(?:buy|purchase|top[- ]?up)[^.;]{0,30}credits|(?:credit|boost) packs?|"
                     r"(?:sms|texts?)[^.;]{0,60}(?:own|separate)[^.;]{0,30}(?:twilio|account|provider)|you bring your own account and pay provider rates", I)

CORE = {'api': r'\bapi\b|rest api|developer access', 'mcp': r'\bmcp\b|model context', 'webhooks': r'webhooks?', 'assistant_access': r'\bassistants?\b|\bagents?\b|ai agents?',
        'integrations': r'integrations?|zapier|\bmake\.com\b|\bn8n\b|pabbly|automations?'}
NONCORE = {'white_label': r'white[- ]?label|custom (?:agency )?domain', 'video': r'\bvideo\b|shorts|tiktok', 'sso': r'\bsso\b|saml', 'team_seats': r'\bseats?\b|team members|agency team|sub-?users',
           'priority_support': r'priority (?:support|sync|queue)|white-glove', 'channels': r'\bchannels?\b'}
CORE_RX = {k: re.compile(v, I) for k, v in CORE.items()}
NONCORE_RX = {k: re.compile(v, I) for k, v in NONCORE.items()}
LOCK_PLAN = re.compile(r"\bcloud\b|\bsaas\b|\benterprise\b|\badd-?ons?\b|\b(?:business|pro|premium|paid|managed|higher|separate|monthly|standard|team|agency) (?:plan|tier|subscription)s?\b|\bsubscription\b|\bupgrade\b", I)
LOCK_WORD = re.compile(r"\bneeds?\b|\brequires?\b|\bonly (?:on|for|in|with|available|from)\b|\bexclusive\b|\breserved\b|\blocked\b|\bgated\b|\bnot included\b|isn'?t included|\bexcluded\b|\bexcept\b|\bexception\b|\bavailable (?:on|with|in)\b|\bseparate\b", I)
NOT_LIVE = re.compile(r'in development|under development|coming soon|on the roadmap|\bplanned\b|not yet (?:available|live|released)', I)
NEG_LOCK = re.compile(r"no (?:cloud|subscription|upgrade) (?:needed|required)|(?:cloud|subscription)[^.;]{0,20}not (?:needed|required)|without (?:a |any )?(?:cloud|subscription)", I)
STOPW = set('about after again being could every first great other should their there these those which while would your tool tools using where within without'.split())

# ---------------------------------------------------------------- helpers
def _clean(x):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', str(x if x is not None else ''))).replace('\u2019', "'").replace('\u2018', "'").strip()

def _sentences(t):
    return [s.strip() for s in re.split(r'(?<=[.!?;])\s+|\s\|\|\s|\n+', t) if len(s.strip()) > 8]

def _yes(v):
    return not re.match(r'^\s*(no|n/?a|none|0|-|—|coming soon|soon|not included)\b', str(v), I)

def _quote(t, m, w=170):
    for s in _sentences(t):
        if s and m.group(0) in s: return s[:w * 2]
    return t[max(0, m.start() - 60): m.end() + w].strip()

def vendor_parts(d):
    """(label, text) pieces authored by the vendor or founder (buyer questions and reviews are excluded: they produced false hits for the API lens)."""
    P = [('card', _clean(' '.join([d.get('name') or '', d.get('card_description') or '']))), ('overview', _clean(d.get('overview_text'))), ('story', _clean(d.get('story_text'))),
         ('features', _clean(' ; '.join(map(str, d.get('features') or [])))), ('terms', _clean(' ; '.join(map(str, d.get('terms') or []))))]
    P += [('faq', _clean(f"{q.get('q')} {q.get('a')}")) for q in d.get('faqs') or []]
    P += [('founder_reply', _clean(q.get('founder_reply'))) for q in d.get('top_questions') or [] if q.get('founder_reply')]
    P += [('founder_post', _clean(x)) for x in d.get('founder_posts') or []]
    for pl in d.get('plans') or []:
        P.append(('tier:' + str(pl.get('name')), _clean(' ; '.join(map(str, list(pl.get('features') or []) + list(pl.get('limits') or []))))))
    return [(a, b) for a, b in P if b]

def providers_in(text):
    return [k for k, rx in PROVIDER_RX.items() if rx.search(text)]

# ---------------------------------------------------------------- 1. AI key
def detect_ai_key(parts, url=''):
    """First-pass detector on vendor-authored text. -> dict(value, providers, quote, basis, definitive, pay_per_use). value 'pending' = needs the vendor docs (never 'unknown')."""
    text = ' \n '.join(t for _, t in parts)
    prov = providers_in(text)
    out = dict(value='pending', providers=prov, quote='', basis='appsumo_text', definitive=False, source=url, pay_per_use=bool(PAYG_RX.search(text)))
    byok = BYOK_ANY.search(text); neg = BYOK_NEG.search(text); inc = INCLUDED_AI.search(text); req = BYOK_REQ.search(text)
    if byok and not neg:
        if req and not inc: out.update(value='byok_required', quote=_quote(text, req), definitive=True)
        elif inc and not req: out.update(value='byok_optional', quote=_quote(text, byok), definitive=True)
        else: out.update(quote=_quote(text, byok))                    # both or neither: scope unclear -> vendor docs decide
    elif inc: out.update(value='included', quote=_quote(text, inc), definitive=True)
    elif not AI_RX.search(text): out.update(value='none_needed', quote='no AI feature mentioned in the vendor-authored AppSumo text', basis='appsumo_text_no_ai', definitive=True)
    return out

# ---------------------------------------------------------------- 2. plan lock
OWN_KEY_RX = re.compile(r"\b(?:with|using|use|via|bring)?\s*your (?:own )?(?:[a-z]+ )?api keys?\b|\bown api keys?\b", I)
def _feature_of(s):
    s = OWN_KEY_RX.sub(' ', s)                                     # 'AI images with your API key' is BYOK, not an API for the buyer
    for k, rx in CORE_RX.items():
        if rx.search(s): return k, True
    for k, rx in NONCORE_RX.items():
        if rx.search(s): return k, False
    return None, False

def detect_plan_lock(parts, plans, rows, url=''):
    """-> list of lock dicts (feature, core, kind, plan, price, quote, source). Text locks come from vendor-authored sentences; tier locks from the tier table."""
    locks, seen = [], set()
    for label, t in parts:
        for s in _sentences(t):
            f, core = _feature_of(s)
            if not f or NEG_LOCK.search(s): continue
            if LOCK_PLAN.search(s) and LOCK_WORD.search(s) and (f, 'other_plan') not in seen:
                seen.add((f, 'other_plan')); locks.append(dict(feature=f, core=core, kind='other_plan', plan=(LOCK_PLAN.search(s).group(0)).lower(), price=None, quote=s[:260], source=url))
            elif NOT_LIVE.search(s) and (f, 'not_live') not in seen and not label.startswith('tier:'):
                seen.add((f, 'not_live')); locks.append(dict(feature=f, core=core, kind='not_live', plan='not released yet', price=None, quote=s[:260], source=url))
    names = [p.get('name') for p in plans]
    for i, r in enumerate(rows or []):
        if i == 0: continue
        for feat, val in r.items():
            f, core = _feature_of(feat)
            if not f or not _yes(val): continue
            if all(not _yes(rows[j].get(feat, 'No')) for j in range(i)) and (f, 'ltd_tier', feat) not in seen:
                seen.add((f, 'ltd_tier', feat))
                locks.append(dict(feature=f, core=core, kind='ltd_tier', plan=names[i], price=round(float(plans[i].get('price') or 0), 2), quote=f'{feat}: {val} (No on {names[0]}) per the AppSumo tier table', source=url))
    return locks

# ---------------------------------------------------------------- 3. overlap
def _kw(d):
    t = ' '.join([d.get('name') or '', d.get('card_description') or '', _clean(d.get('overview_text'))[:260]])
    return {w for w in re.findall(r'[a-z]{5,}', t.lower()) if w not in STOPW}

def named_overlap(d, prim, funcs, owned_rows, cov_prim, cov_sec, limit=6):
    """Specific owned tools ranked by: covers the primary function, then keyword match with what the deal does (card + headline) in the owned tool's feature list, then usefulness."""
    kw = _kw(d); names = list(dict.fromkeys(list(cov_prim) + [n for v in cov_sec.values() for n in v]))
    rank = {'High': 0, 'Med': 1, 'Low': 2}
    def key(n):
        r = owned_rows.get(n) or {}; blob = (str(r.get('key_features', '')) + ' ' + str(r.get('plan_limits', '')) + ' ' + str(r.get('best_use', ''))).lower()
        return (0 if n in cov_prim else 1, -sum(1 for w in kw if w in blob), rank.get(r.get('usefulness_rerated'), 3), n)
    top = sorted(names, key=key)
    return top[:limit], len(names)

def overlap_eval(d, prim, funcs, gap_val, owned_rows, cov_prim, cov_sec, override=None):
    """level: heavy = primary function already covered (GAP <= 1.5, same line the v8.2 scorer already caps); partial = a secondary function is covered; light = marginal; none."""
    tools, n = named_overlap(d, prim, funcs, owned_rows, cov_prim, cov_sec)
    level = 'heavy' if gap_val <= 1.5 else 'partial' if gap_val <= 3.9 else 'light' if gap_val < 5.0 else 'none'
    ov = override or {}
    if ov.get('level') in OVERLAP_LEVELS: level = ov['level']
    note = ov.get('note') or ('no owned tool covers this function' if not n else f"{n} owned tool(s) cover {'the primary function' if cov_prim else 'a secondary function'}: {', '.join(tools)}")
    return dict(level=level, tools=ov.get('tools') or tools, n_tools=n, covers_primary=bool(cov_prim), note=note, clearly_better=ov.get('clearly_better') or '', source=ov.get('source', 'capabilities.csv + capability-pools.md'))

def load_owned_rows(path):
    try: return {r['name']: r for r in csv.DictReader(open(path))}
    except Exception: return {}

# ---------------------------------------------------------------- resolution
def resolve(d, slug, plans, rows, ovr=None, cache=None, appsumo_url=''):
    """Resolve the AI-key and plan-lock gates. -> dict(ai=..., lock=..., usage_costs=[...], pending=[reasons])."""
    appsumo_url = appsumo_url or d.get('url') or f'https://appsumo.com/products/{slug}/'
    parts = vendor_parts(d); pending = []
    text_ai = detect_ai_key(parts, appsumo_url)
    text_locks = detect_plan_lock(parts, plans, rows, appsumo_url)
    usage = []
    if (ovr or cache):
        src = ovr or cache
        ai = dict(value=src['ai_key_requirement'], providers=list(src.get('ai_key_providers') or []), quote=src.get('ai_quote', ''), basis=src.get('ai_basis', 'override' if ovr else 'vendor_crawl'),
                  definitive=True, source=src.get('ai_source', appsumo_url), note=src.get('ai_note', ''), included_credits=bool(src.get('ai_included_credits')))
        locks = [dict(l) for l in src.get('locks') or []]
        lock_basis = 'override' if ovr else src.get('lock_basis', 'vendor_crawl'); lock_src = src.get('lock_source', appsumo_url)
        usage = list(src.get('usage_costs') or [])
        # AppSumo-page tier locks are always kept even if the verified record only lists vendor findings
        have = {(l['feature'], l['kind']) for l in locks}
        locks += [l for l in text_locks if l['kind'] == 'ltd_tier' and (l['feature'], l['kind']) not in have]
        verified_at = src.get('verified_at', '')
        if ai['value'] == 'pending': pending.append('ai_key_requirement still unresolved after the vendor crawl (needs a hand-verified override)')
        if lock_basis == 'pending': pending.append('feature_plan_lock: fewer than 2 vendor pages could be read (needs a hand-verified override or the Notte/Bright Data fallback)')
    else:
        ai = dict(text_ai, note='', included_credits=text_ai['value'] in ('included', 'byok_optional'))
        locks = text_locks; lock_basis = 'appsumo_text'; lock_src = appsumo_url; verified_at = ''
        if ai['value'] == 'pending': pending.append('ai_key_requirement not resolved (AI mentioned, key/credit terms not stated on the AppSumo page; run verify_gates / build_dossier)')
        if not any(l['kind'] in ('other_plan', 'not_in_ltd') and l['core'] for l in locks):
            pending.append('feature_plan_lock not verified against the vendor pricing/docs pages (run verify_gates / build_dossier)')
        if text_ai['pay_per_use']: usage.append('AppSumo page mentions pay-per-use credits, packs or a separate provider account')
    if ai['value'] not in AI_KEY_VALUES + ('pending',): raise ValueError(f"bad ai_key_requirement {ai['value']!r}")
    for l in locks:
        if l['kind'] not in LOCK_KINDS: raise ValueError(f"bad lock kind {l['kind']!r}")
    return dict(ai=ai, locks=locks, lock_basis=lock_basis, lock_source=lock_src, usage_costs=usage, pending=pending, verified_at=verified_at)

# ---------------------------------------------------------------- verdict ceiling
def _prov_txt(ai):
    p = [x for x in ai['providers'] if x not in OWNED_AI_KEYS]
    nm = {'openai': 'OpenAI', 'anthropic': 'Claude', 'gemini': 'Gemini', 'xai': 'Grok'}
    return '/'.join(nm.get(x, x) for x in p) or 'AI provider'

def apply_gates(g, ctx):
    """g = dict(ai, locks, overlap, pending, usage_costs); ctx = dict(potential, gap, prim, verdict). -> dict(cap, reasons, flags, status, passed).
    cap is the HIGHEST verdict the gates allow ('Skip'|'Watch'|None=no limit). reasons[] are plain English (what James reads)."""
    ai, ov = g['ai'], g['overlap']; reasons, flags, cap = [], [], None
    def lower(to, why):
        nonlocal cap
        order = ['Skip', 'Watch', 'Test', 'Buy']
        reasons.append(why)
        if cap is None or order.index(to) < order.index(cap): cap = to
    byok_only = ai['value'] == 'byok_required' and not ai.get('included_credits')
    no_other_value = ctx.get('potential', 5) < 3 or ctx.get('gap', 5) < 3 or ov['level'] == 'heavy'
    if byok_only:
        prov = _prov_txt(ai)
        if no_other_value: lower('Skip', f"needs a separately billed {prov} API key you don't have, and it adds little beyond the AI output (BYOK only, no included AI credits)")
        else: lower('Watch', f"needs a separately billed {prov} API key you don't have (BYOK only, no included AI credits; Claude/ChatGPT/Grok subscriptions do not include API keys)")
    elif ai['value'] == 'byok_optional':
        flags.append(('AI included, but BYOK is offered for some features (' if ai.get('included_credits', True) else 'one optional AI feature needs your own API key, no credits included (') + _prov_txt(ai) + ')')
    hard = [l for l in g['locks'] if l['core'] and l['kind'] in ('other_plan', 'not_in_ltd')]
    if hard:
        lower('Watch', 'core feature locked to a different plan than the lifetime deal: ' + '; '.join(f"{l['feature']} ({l['plan']})" for l in hard[:3]))
    for l in g['locks']:
        if l['kind'] == 'ltd_tier' and l['core']: flags.append(f"{l['feature']} only from {l['plan']}" + (f" (${l['price']:g})" if l.get('price') else ''))
        elif l['kind'] == 'not_live' and l['core']: flags.append(f"{l['feature']} not live yet (vendor says in development)")
        elif l['kind'] in ('other_plan', 'not_in_ltd') and not l['core']: flags.append(f"{l['feature']} needs {l['plan']} (not core)")
    if ov['level'] == 'heavy' and not ov.get('clearly_better'):
        lower('Skip' if byok_only else 'Watch', 'owned tools already do this: ' + ', '.join(ov['tools'][:4]) + ' (heavy overlap, not clearly better)')
    elif ov['level'] == 'partial': flags.append('partial overlap with owned tools: ' + ', '.join(ov['tools'][:4]))
    if g['pending']: lower('Watch', 'gate not verified yet: ' + '; '.join(g['pending'][:2]))
    for u in g.get('usage_costs') or []: flags.append('usage cost: ' + u)
    return dict(cap=cap, reasons=reasons, flags=flags, status='pending' if g['pending'] else 'verified', passed=cap is None)

def gate_columns(g, res):
    """flat strings for the CSV / NCB shadow columns."""
    return dict(ai_key_requirement=g['ai']['value'], ai_key_providers='|'.join(g['ai']['providers']), ai_key_note=(g['ai'].get('note') or g['ai'].get('quote') or '')[:240], ai_key_source=g['ai'].get('source', ''),
                feature_plan_lock='; '.join(f"{l['feature']}:{l['kind']}:{l['plan']}" for l in g['locks']) or 'none', feature_plan_lock_quote=' || '.join(l['quote'] for l in g['locks'] if l['kind'] in ('other_plan', 'not_in_ltd'))[:400],
                overlap_level=g['overlap']['level'], overlap_tools='|'.join(g['overlap']['tools']), gate_status=res['status'], gate_cap=res['cap'] or '', gate_reasons=' | '.join(res['reasons']), gate_flags=' | '.join(res['flags']))

# ---------------------------------------------------------------- vendor crawl (network; used by build_dossier / verify_gates CLI only)
VENDOR_PATHS = ['/', '/pricing', '/plans', '/features', '/faq', '/docs', '/ai', '/integrations', '/api', '/mcp']
LINK_RX = re.compile(r'pric|plan|faq|doc|\bai\b|billing|compar|byok|api|integrat|help', I)

def _strip_html(h):
    h = re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', ' ', h or '')
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h))

def crawl_gate_pages(vendor_url, F, max_pages=14):
    """Fetch pricing / docs / FAQ pages. -> list of dict(url, ok, text). F is verify_api.Fetcher (or a fake with .get(url))."""
    if not vendor_url: return []
    u = urllib.parse.urlparse(vendor_url if '//' in vendor_url else 'https://' + vendor_url)
    host = u.netloc
    # Always try https first. Stored deal JSON sometimes has http://, and those hosts often
    # return 500 to plaintext HTTP while https:// works (lunacal.ai, adaptlypost.com, etc.).
    pages, seen = [], set()
    def visit(url):
        k = url.split('#')[0].rstrip('/')
        if k in seen or len(seen) >= max_pages: return None
        seen.add(k); r = F.get(url); txt = _strip_html(r.get('body') or '')
        rec = dict(url=r.get('final') or url, code=r.get('code'), ok=r.get('code') == 200 and len(txt) > 300, text=txt); pages.append(rec); return r
    def home_ok(base):
        r = visit(base + '/')
        return r if r and r.get('code') == 200 else None
    https_base, http_base = f'https://{host}', f'http://{host}'
    home = home_ok(https_base)
    base = https_base if home is not None else http_base
    if home is None:
        home = home_ok(http_base)
    for p in VENDOR_PATHS:
        if p == '/':
            continue
        r = visit(base + p)
        if r and r.get('code') == 200 and home is None:
            home = r
    if home:
        for m in re.finditer(r'(?is)<a\b[^>]*href=["\']([^"\'#]+)["\'][^>]*>(.*?)</a>', home.get('body') or ''):
            href = urllib.parse.urljoin(home.get('final') or base, m.group(1)); hp = urllib.parse.urlparse(href)
            if hp.scheme in ('http', 'https') and hp.netloc.split('.')[-2:] == u.netloc.split('.')[-2:] and LINK_RX.search(_strip_html(m.group(2))[:40] + ' ' + hp.path): visit(href)
    return pages

def verify_from_pages(d, slug, plans, rows, pages, today=''):
    """Build a verified gate record (the shape of GATE_OVR / the cache) from the AppSumo deal + crawled vendor pages. Evidence only, no judgement calls:
    byok_required needs required-strength wording; anything ambiguous is left to the hand-verified override."""
    appsumo_url = d.get('url') or f'https://appsumo.com/products/{slug}/'
    parts = vendor_parts(d); ok = [p for p in pages if p['ok']]
    vparts = [('vendor:' + p['url'], p['text']) for p in ok]
    ai = detect_ai_key(parts, appsumo_url)
    vai = detect_ai_key(vparts, ok[0]['url'] if ok else '') if ok else None
    if ai['value'] == 'pending' and vai and vai['definitive']: ai = vai
    elif ai['value'] == 'none_needed' and vai and vai['value'] in ('byok_required', 'byok_optional'): ai = vai     # the vendor site beats an AppSumo page that is silent on AI keys
    locks = detect_plan_lock(parts, plans, rows, appsumo_url)
    for p in ok:
        for l in detect_plan_lock([('vendor', p['text'])], plans, [], p['url']):
            if l['kind'] != 'not_live' and (l['feature'], l['kind']) not in {(x['feature'], x['kind']) for x in locks}: locks.append(l)
    rec = dict(ai_key_requirement=ai['value'] if ai['value'] != 'pending' else 'pending', ai_key_providers=ai['providers'], ai_quote=ai['quote'], ai_source=ai['source'], ai_basis='vendor_crawl' if ai.get('source') != appsumo_url else 'appsumo_text',
               ai_included_credits=ai['value'] in ('included', 'byok_optional'), locks=locks, lock_basis='vendor_crawl' if len(ok) >= 2 else 'pending',
               lock_source=', '.join(p['url'] for p in ok[:6]), pages_checked=[f"{p['url']} [{p['code']}]" for p in pages], verified_at=today, usage_costs=[])
    return rec
