"""Offline tests for the v8.2 API lens + verify_api.py (no network, no AI). Run: python3 test_v8_2.py   (also run test_v8.py)"""
import ast, datetime as dt, os, re, sys, tempfile, unittest
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
os.environ.setdefault('APPSUMO_API_CACHE', os.path.join(tempfile.gettempdir(), 'no-such-api-cache.json'))
import api_scoring_v8_2 as A
import score_v8_2 as S
import verify_api as V
V.resolves = lambda h: False          # never touch DNS

FIVE = ['api_and_mcp', 'api', 'mcp', 'webhook_only', 'no_api']

def deal(slug, name='Widget', extra='', plans=None):
    return {'slug': slug, 'name': name, 'card_description': 'Tool. ' + extra, 'overview_text': 'A tool. ' + extra, 'product_url': 'https://example-vendor.test/',
            'plans': plans or [{'name': 'Tier 1', 'price': 59, 'tier': 1, 'limits': ['Credits: 1,000 per month']}, {'name': 'Tier 2', 'price': 118, 'tier': 2, 'limits': ['Credits: 5,000 per month']}],
            'review_count': 60, 'average_rating': 4.8, 'refundable_days': 60, 'vendor': {'founded_at': '2019-01-01'}}

class FakeFetcher:
    def __init__(self, pages, fail_all=False): self.pages, self.fail_all = pages, fail_all
    def get(self, url):
        if self.fail_all: return dict(url=url, final=url, code=0, body='', err='URLError: boom')
        u = url.split('#')[0]
        for k in (u, u.rstrip('/'), u.rstrip('/') + '/'):
            if k in self.pages: return dict(url=url, final=k, code=200, body=self.pages[k], err=None)
        return dict(url=url, final=url, code=404, body='', err=None)
    raw = get

def page(body, links=()):
    return '<html><body><nav>' + ''.join(f'<a href="{h}">{t}</a>' for h, t in links) + '</nav><main>' + (body + ' lorem ipsum dolor sit amet. ') * 12 + '</main></body></html>'

class Enum(unittest.TestCase):
    def test_five_values_no_unknown(self):
        self.assertEqual(list(A.STATUSES), FIVE)
        self.assertEqual(A.BASE, {'api_and_mcp': 5.0, 'api': 4.5, 'mcp': 4.0, 'webhook_only': 3.0, 'no_api': 0.0})
        for fn in ('api_scoring_v8_2.py', 'verify_api.py', 'score_v8_2.py', 'overrides_api_v8_2.py'):
            src = open(os.path.join(HERE, fn)).read()
            self.assertFalse(re.search(r"api_status\W+(=|==)\W+'unknown'|'unknown'\s*:\s*\d|known_no_api|known_api", src), fn)
    def test_score_rules(self):
        p = [49, 98, 300]
        self.assertEqual(A.score_api('api_and_mcp', 0, p), 5.0)          # 5.0 + 0.5 entry bonus, clamped to 5
        self.assertEqual(A.score_api('api', 0, p), 5.0)                  # 4.5 + 0.5
        self.assertEqual(A.score_api('api', 1, p), 4.5)                  # 2x entry: no adjustment
        self.assertEqual(A.score_api('api', 2, p), 4.0)                  # 6.1x entry (> 2.5x): -0.5
        self.assertEqual(A.score_api('mcp', 0, p), 4.5)                  # 4.0 + 0.5
        self.assertEqual(A.score_api('webhook_only', 1, p), 3.0)
        self.assertEqual(A.score_api('api', 0, p, ltd_access='not_stated'), 4.0)   # 5.0 - 1.0
        self.assertEqual(A.score_api('api', 0, p, tier_assumed=True), 4.5)         # no entry bonus when the tier is only assumed
        self.assertEqual(A.score_api('mcp', 0, p, bot_usable=False), 2.0)
        self.assertEqual(A.score_api('no_api'), 0.0)
        with self.assertRaises(ValueError): A.score_api('unknown')

class Scorer(unittest.TestCase):
    def test_pending_is_not_an_api_status_and_never_buy_test_verify(self):
        z = S.score(deal('t-pending'), None, [], dt.date(2026, 12, 2))
        self.assertTrue(z['api']['pending']); self.assertIsNone(z['api']['status'])
        self.assertNotIn(z['v'], ('Buy', 'Test', 'Verify'))
        self.assertTrue(any('API verification pending' in w for w in z['why']))
    def test_override_no_api(self):
        S.API_OVR['t-none'] = dict(status='no_api', note='x', url='https://example.test/', verified_at='2026-12-02')
        try: z = S.score(deal('t-none'), None, [], dt.date(2026, 12, 2))
        finally: S.API_OVR.pop('t-none')
        self.assertEqual((z['api']['status'], z['api']['score'], z['api']['pending']), ('no_api', 0.0, False))
        self.assertEqual(z['api']['source'], 'https://example.test/')
    def test_cache_record_used_and_weight_flat_15(self):
        S.API_CACHE['t-cache'] = dict(api_status='api_and_mcp', api_unlock_idx=0, api_ltd_access='confirmed', api_source='https://v.test/docs', api_verified_at='2026-12-02', api_note='n')
        try: z = S.score(deal('t-cache'), None, [], dt.date(2026, 12, 2))
        finally: S.API_CACHE.pop('t-cache')
        self.assertEqual((z['api']['status'], z['api']['score']), ('api_and_mcp', 5.0))
        self.assertAlmostEqual(S.W_H90['API'] * .25 * 100, 15.0)
        self.assertAlmostEqual(sum(S.W_H90.values()), 1.0)

class Verifier(unittest.TestCase):
    base = 'https://example-vendor.test'
    def run_v(self, pages, fail=False, d=None):
        return V.verify(d or deal('t-v'), FakeFetcher(pages, fail))
    def test_api_docs_found(self):
        r = self.run_v({self.base + '/': page('Project management for teams.', [('/docs', 'API docs')]), self.base + '/docs': page('REST API reference. Authentication: bearer token. Endpoints: POST /v1/items. Rate limit 60/min.')})
        self.assertEqual(r['api_status'], 'api'); self.assertTrue(r['api_source'].startswith('https://example-vendor.test/docs'))
        self.assertFalse(r['retry_needed'])
    def test_no_api_after_adequate_crawl(self):
        r = self.run_v({self.base + '/': page('A simple invoicing app for freelancers.', [('/pricing', 'Pricing')]), self.base + '/pricing': page('Plans: Free, Pro. Unlimited invoices.')})
        self.assertEqual(r['api_status'], 'no_api'); self.assertEqual(r['api_basis'], 'absence_after_crawl'); self.assertEqual(r['api_score'], 0.0)
    def test_outbound_and_byok_are_not_an_api(self):
        r = self.run_v({self.base + '/': page('Connect any WooCommerce store through the REST API. Bring your own API key from Google Gemini under Settings.', [('/pricing', 'Pricing')]), self.base + '/pricing': page('All plans support secure WooCommerce REST API connections. Stripe Checkout sessions with webhooks.')})
        self.assertEqual(r['api_status'], 'no_api')
    def test_fetch_failure_is_retry_never_unknown(self):
        r = self.run_v({}, fail=True)
        self.assertTrue(r['retry_needed']); self.assertIsNone(r.get('api_status'))
    def test_thin_js_page_is_retry(self):
        r = self.run_v({self.base + '/': '<html><body><div id="root"></div><script src="/app.js"></script></body></html>'})
        self.assertTrue(r['retry_needed'])
    def test_never_emits_unknown(self):
        for pages, fail in (({}, True), ({self.base + '/': page('x')}, False)):
            r = self.run_v(pages, fail); self.assertNotEqual(str(r.get('api_status')).lower(), 'unknown')
            self.assertIn(r.get('api_status'), FIVE + [None])

class NoNetworkInScorer(unittest.TestCase):
    BANNED = {'socket', 'urllib', 'urllib.request', 'http', 'http.client', 'requests', 'httpx', 'aiohttp', 'subprocess', 'openai', 'anthropic', 'xai_sdk'}
    def test_pure_modules(self):
        for fn in ('score_v8_2.py', 'api_scoring_v8_2.py', 'overrides_api_v8_2.py'):
            mods = set()
            for n in ast.walk(ast.parse(open(os.path.join(HERE, fn)).read())):
                if isinstance(n, ast.Import): mods |= {a.name for a in n.names}
                elif isinstance(n, ast.ImportFrom): mods.add(n.module or '')
            self.assertFalse(mods & self.BANNED, (fn, mods & self.BANNED))

if __name__ == '__main__': unittest.main(verbosity=2)
