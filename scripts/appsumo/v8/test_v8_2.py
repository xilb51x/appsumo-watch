"""Offline tests for the v8.2 API lens + verify_api.py (no network, no AI). Run: python3 test_v8_2.py   (also run test_v8.py)"""
import ast, datetime as dt, os, re, sys, tempfile, unittest
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
os.environ.setdefault('APPSUMO_API_CACHE', os.path.join(tempfile.gettempdir(), 'no-such-api-cache.json'))
import api_scoring_v8_2 as A
import score_v8_2 as S
import verify_api as V
import verify_deal as VD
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
        self.assertEqual(A.BASE, {'api_and_mcp': 4.5, 'api': 3.5, 'mcp': 3.5, 'webhook_only': 2.0, 'no_api': 0.0})   # Dec 3 recalibration (was 5.0/4.5/4.0/3.0/0)
        for fn in ('api_scoring_v8_2.py', 'verify_api.py', 'score_v8_2.py', 'overrides_api_v8_2.py'):
            src = open(os.path.join(HERE, fn)).read()
            self.assertFalse(re.search(r"api_status\W+(=|==)\W+'unknown'|'unknown'\s*:\s*\d|known_no_api|known_api", src), fn)
    def test_score_rules(self):
        p = [49, 98, 300]
        self.assertEqual(A.score_api('api_and_mcp', 0, p), 5.0)          # 4.5 + 0.5 entry bonus = 5.0 (the only way to reach 5)
        self.assertEqual(A.score_api('api_and_mcp', 1, p), 4.5)          # 2x entry: no adjustment
        self.assertEqual(A.score_api('api', 0, p), 4.0)                  # 3.5 + 0.5
        self.assertEqual(A.score_api('api', 1, p), 3.5)                  # 2x entry: no adjustment
        self.assertEqual(A.score_api('api', 2, p), 3.0)                  # 6.1x entry (> 2.5x): -0.5
        self.assertEqual(A.score_api('mcp', 0, p), 4.0)                  # 3.5 + 0.5
        self.assertEqual(A.score_api('webhook_only', 1, p), 2.0)
        self.assertEqual(A.score_api('webhook_only', 0, p), 2.5)
        self.assertEqual(A.score_api('api', 0, p, ltd_access='not_stated'), 3.0)   # 4.0 - 1.0
        self.assertEqual(A.score_api('api', 0, p, tier_assumed=True), 3.5)         # no entry bonus when the tier is only assumed
        self.assertEqual(A.score_api('mcp', 0, p, bot_usable=False), 1.5)          # bot-unusable cap (was 2.0)
        self.assertEqual(A.score_api('api_and_mcp', 0, p, bot_usable=False), 1.5)
        self.assertEqual(A.BOT_UNUSABLE_CAP, 1.5)
        self.assertEqual(A.score_api('no_api'), 0.0)
        with self.assertRaises(ValueError): A.score_api('unknown')

class Recalibration(unittest.TestCase):
    """Dec 3 2026 recalibration (James): API 15% -> 8% flat, RISK/ECON no longer inflated, unverified regex tags discounted, standout stretch above 70."""
    def flat(self):
        f = {}
        for h, hw in ((S.W_H90, .25), (S.W_H12, .40), (S.W_H36, .35)):
            for k, w in h.items(): f[k] = f.get(k, 0) + hw * w * 100
        return f
    def test_flat_weights(self):
        f = self.flat()
        self.assertAlmostEqual(sum(f.values()), 100.0, places=6)
        self.assertAlmostEqual(f['API'], 8.0, places=6)                       # was 15.0
        for k in ('GAP', 'POTENTIAL', 'PRODUCE', 'PROOF'): self.assertGreater(f[k], {'GAP': 11.75, 'POTENTIAL': 22.5, 'PRODUCE': 10, 'PROOF': 10.5}[k])
        self.assertAlmostEqual(f['RISK'], 2.5, places=6); self.assertAlmostEqual(f['BREADTH'], 5.25, places=6)
        for w in (S.W_H90, S.W_H12, S.W_H36): self.assertAlmostEqual(sum(w.values()), 1.0, places=9)
    def test_risk_not_inflated(self):
        young = S.risk_pts(60, 'feature_license', 1, 5.0, 800, 0)          # 60d refund, 2y vendor, one review: an ordinary deal
        self.assertTrue(3.0 <= young <= 3.5, young)
        unproven = S.risk_pts(60, 'feature_license', 0, None, 30, 0)        # brand-new vendor, no reviews
        self.assertLess(unproven, 3.0)
        proven = S.risk_pts(60, 'monthly_refill', 400, 4.8, 2000, 4)        # established, 400 reviews, clean credits
        self.assertGreaterEqual(proven, 4.5); self.assertLessEqual(proven, 5.0)
        self.assertEqual(S.risk_pts(0, 'feature_license', 400, 4.8, 2000, 0) < 4.0, True)      # non-refundable can never be low risk
        self.assertLess(S.risk_pts(60, 'expiring_pool', 400, 4.8, 2000, 4), proven)              # expiring credits cost risk
        self.assertLess(S.risk_pts(60, 'monthly_refill+delayed_unlock', 400, 4.8, 2000, 4), proven)
        for args in ((60, 'unlimited', 10**6, 5.0, 10**5, 0), (0, 'expiring_pool', 0, None, 1, 0)): self.assertTrue(0 <= S.risk_pts(*args) <= 5)
    def test_econ_differentiates(self):
        avg = S.econ_pts('feature_license', 59); self.assertEqual(avg, 3.0)               # an ordinary LTD
        self.assertGreater(S.econ_pts('unlimited', 25, True), 4.5)                        # unlimited + cheap entry + 2x-per-$ step-up
        self.assertLess(S.econ_pts('one_time_pool', 59), 1.5); self.assertLess(S.econ_pts('expiring_pool', 59), 1.0)
        self.assertLess(S.econ_pts('feature_license+delayed_unlock', 59), avg)
        self.assertLess(S.econ_pts('feature_license', 199), avg)                           # expensive entry tier
        self.assertEqual(S.econ_pts('feature_license', None), 3.0)
        self.assertEqual(max(S.econ_pts(c, 10, True) for c in S.ECON), 5.0)
    def test_standout_stretch(self):
        self.assertEqual(S.standout_stretch(65.0), 65.0); self.assertEqual(S.standout_stretch(70.0), 70.0)    # cut points stay put
        self.assertEqual(S.standout_stretch(78.0), 82.0); self.assertEqual(S.standout_stretch(120.0), 100.0)
    def test_regex_tag_discount_and_verified_not_discounted(self):
        S.API_OVR['t-reg'] = dict(status='api', kinds={'api'}, note='x', url='https://example.test/', verified_at='2026-12-03')
        S.API_OVR['t-ver'] = dict(S.API_OVR['t-reg'])
        for k in ('t-reg', 't-ver'):          # Dec 4 gates: an unverified AI-key/plan-lock gate caps a deal at Watch, so give both synthetic deals a verified (clean) gate record
            S.GATE_OVR[k] = dict(ai_key_requirement='none_needed', ai_key_providers=[], ai_included_credits=False, ai_quote='test', ai_source='test', locks=[], lock_source='test', usage_costs=[], overlap=dict(note='test'), verified_at='2026-12-04')
        try:
            a = S.score(deal('t-reg', 'SEO Rank Widget', 'seo rank tracker'), None, [], dt.date(2026, 12, 3))
            S.OVR['t-ver'] = dict(functions=list(a['functions']))      # hand tag = the same functions the regex found
            b = S.score(deal('t-ver', 'SEO Rank Widget', 'seo rank tracker'), None, [], dt.date(2026, 12, 3))
        finally: S.API_OVR.pop('t-reg'); S.API_OVR.pop('t-ver'); S.OVR.pop('t-ver'); S.GATE_OVR.pop('t-reg'); S.GATE_OVR.pop('t-ver')
        self.assertIn(a['tag_src'], ('regex', 'auto_verified')); self.assertEqual(b['tag_src'], 'verified')   # a regex Buy/Test is auto-verified (Dec 3); the -3 discount still applies
        self.assertTrue(any('unverified regex function tag' in w for w in a['why'])); self.assertFalse(any('unverified regex function tag' in w for w in b['why']))
        self.assertEqual(S.TAG_UNVERIFIED, 3.0)
        self.assertNotEqual(a['v'], 'Verify'); self.assertLess(a['q'], b['q'])
        if a['v'] in ('Buy', 'Test'): self.assertTrue(any(w.startswith('AUTO-VERIFY') for w in a['why']))   # a regex Buy/Test only stands after the automated check      # same deal, same evidence: the hand-tagged one scores higher
    def test_scoring_version_unchanged(self):
        self.assertEqual(S.VERSION, 'v8.2')      # the dashboard (shape.mts / format.js MODEL) filters on scoring_version == 'v8.2'

VERDICTS = ('Buy', 'Test', 'Watch', 'Owned', 'Skip')

class NoVerify(unittest.TestCase):
    """James t92u/t93u (Dec 3 2026): there is never a 'Verify' verdict; verification is the automation's job (verify_deal.auto_verify)."""
    def _api(self, slug, **kw):
        S.API_OVR[slug] = dict(dict(kinds={'api', 'mcp'}, from_tier=0, note='x', url='https://example.test/docs', verified_at='2026-12-03'), **kw)
    def _good(self, slug, card='SEO rank tracker for local businesses', **kw):
        d = deal(slug, 'Rank Widget', card)
        d['card_description'] = card; d['overview_text'] = card + '. Track local SEO rank every day. SEO rank tracker reports.'
        d['review_count'] = 300; d['average_rating'] = 4.9; d['rating_dist'] = {'1': 2, '2': 1, '3': 3, '4': 20, '5': 274}
        d['listing_type'] = 'select'; d['tags'] = ['customer-fave']; d.update(kw); return d
    def test_source_has_no_verify_verdict(self):
        src = open(os.path.join(HERE, 'score_v8_2.py')).read()
        self.assertNotRegex(src, r"v = 'Verify'|'Verify':\s*\d|in \('Buy', 'Test', 'Verify'\)")
        self.assertNotIn("'Verify'", open(os.path.join(HERE, 'verify_deal.py')).read().replace("never emits 'Verify'", ''))
    def test_regex_buy_is_auto_verified_never_verify(self):
        self._api('t-av1')
        try:
            out = [S.score(self._good('t-av1'), None, [], dt.date(2026, 12, 3)),
                   S.score(self._good('t-av1', card='Tool.'), None, [], dt.date(2026, 12, 3)),
                   S.score(deal('t-av1', 'Rank Widget', 'seo rank tracker'), None, [], dt.date(2026, 12, 3))]
        finally: S.API_OVR.pop('t-av1')
        for z in out:
            self.assertIn(z['v'], VERDICTS); self.assertNotEqual(z['v'], 'Verify')
    def test_auto_verify_outcomes(self):
        F = S.FUNC_RX; kw = dict(func_rx=F, strip=S.strip, plans=[{'name': 'T1', 'price': 59, 'limits': ['Projects: 5']}], api=dict(status='api', ltd='confirmed', basis='appsumo_tier_table', pending=False),
                                 credit_model='monthly_refill', confidence='Proven', n_reviews=300, rating=4.9, low_reviews=3, runtime='cloud', gap=5.0, owned_cov=[],
                                 deadline_dt=None, run_dt=dt.datetime(2026, 12, 3, tzinfo=dt.timezone.utc), verdict='Buy')
        d = {'name': 'Rank Widget', 'card_description': 'SEO rank tracker for local businesses', 'overview_text': 'SEO rank tracker.'}
        body = 'SEO rank tracker. Track your local SEO rank. Rank tracker reports.'
        prim = next(k for k, rx in S.FUNC if rx.search(d['card_description']))
        r = VD.auto_verify(d, prim=prim, funcs=[prim], body=body, **kw)
        self.assertEqual((r['verdict'], r['tag_src'], r['passed']), ('Buy', 'auto_verified', True))
        r = VD.auto_verify(d, prim=prim, funcs=[prim], body=body, **dict(kw, confidence='Unproven'))           # soft fail -> Test
        self.assertEqual(r['verdict'], 'Test')
        r = VD.auto_verify(d, prim=prim, funcs=[prim], body=body, **dict(kw, api=dict(status='api', ltd='not_stated', pending=False)))
        self.assertEqual(r['verdict'], 'Test')
        r = VD.auto_verify(d, prim=prim, funcs=[prim], body=body, **dict(kw, gap=1.5, owned_cov=['OwnedTool']))  # owned overlap -> Watch
        self.assertEqual(r['verdict'], 'Watch')
        r = VD.auto_verify(d, prim=prim, funcs=[prim], body=body, **dict(kw, credit_model='one_time_pool'))
        self.assertEqual(r['verdict'], 'Watch')
        r = VD.auto_verify(d, prim=prim, funcs=[prim], body=body, **dict(kw, deadline_dt=dt.datetime(2026, 12, 1, tzinfo=dt.timezone.utc)))   # ended -> Skip
        self.assertEqual(r['verdict'], 'Skip')
        wrong = next(k for k, _ in S.FUNC if k != prim and k != 'other')                                      # a tag the vendor never claims
        r = VD.auto_verify(d, prim=wrong, funcs=[wrong], body=body, **kw)
        self.assertEqual((r['verdict'], r['tag_src']), ('Watch', 'regex'))
        tpl = {'name': 'Social Media Canva Template Bundle', 'card_description': '500+ Canva Templates'}
        r = VD.auto_verify(tpl, prim=prim, funcs=[prim], body=body, **dict(kw, plans=[{'name': 'Bundle', 'price': 59, 'limits': ['Includes 16 Template Packs']}]))
        self.assertEqual(r['verdict'], 'Watch'); self.assertTrue(any('digital asset' in h for h in r['hard']))
        for v in ('Buy', 'Test'):
            self.assertIn(VD.auto_verify(d, prim=prim, funcs=[prim], body=body, **dict(kw, verdict=v))['verdict'], ('Buy', 'Test', 'Watch', 'Skip'))
    def test_feature_rollout_changes_fingerprint_without_unpinning_functions(self):
        a = {'features': ['Review requests'], 'plans': [{'name': 'Tier 1', 'features': ['Sites: 1'], 'limits': ['Credits: 100']}]}
        b = {'features': ['Review requests', 'Public API and MCP'], 'plans': a['plans']}
        self.assertTrue(S.feature_fingerprint(a))
        self.assertEqual(S.feature_fingerprint(a), S.feature_fingerprint({'plans': list(a['plans']), 'features': list(a['features'])}))
        self.assertNotEqual(S.feature_fingerprint(a), S.feature_fingerprint(b))
        self.assertEqual(S.feature_fingerprint({}), '')
        S.OVR['t-fp'] = dict(functions=['review_mgmt'], verdict='Watch', audited='2026-12-03', audit_note='x')
        self._api('t-fp')
        try:
            d1 = self._good('t-fp'); d1['features'] = ['Review widget']
            d2 = self._good('t-fp'); d2['features'] = ['Review widget', 'MCP server for reviews']
            z1 = S.score(d1, None, [], dt.date(2026, 12, 3))
            z2 = S.score(d2, None, [], dt.date(2026, 12, 3))
        finally:
            S.OVR.pop('t-fp', None); S.API_OVR.pop('t-fp', None)
        self.assertEqual(z1['functions'], ['review_mgmt'])
        self.assertEqual(z2['functions'], ['review_mgmt'])
        self.assertEqual(z1['v'], z2['v'])
        fp1 = [w for w in z1['why'] if w.startswith('features fp ')]
        fp2 = [w for w in z2['why'] if w.startswith('features fp ')]
        self.assertEqual(fp1, ['features fp ' + S.feature_fingerprint(d1)])
        self.assertNotEqual(fp1, fp2)

    def test_hand_audit_verdict_is_final_and_has_a_note(self):
        import overrides_v8 as O
        audited = {s: o for s, o in O.OVR.items() if 'verdict' in o}
        self.assertGreaterEqual(len(audited), 46)
        for s, o in audited.items():
            self.assertIn(o['verdict'], ('Buy', 'Test', 'Watch', 'Skip'), s)
            self.assertTrue(o.get('functions') and o.get('audit_note') and o.get('audited'), s)
            self.assertTrue(all(f in S.FUNC_RX for f in o['functions']), (s, o['functions']))
    def test_hand_audit_ended_deal_is_skip(self):
        S.OVR['t-hand'] = dict(functions=['review_mgmt'], verdict='Buy', audited='2026-12-03', audit_note='x'); self._api('t-hand')
        try:
            d = self._good('t-hand', has_ended=True)
            z = S.score(d, None, [], dt.date(2026, 12, 3))
        finally: S.OVR.pop('t-hand'); S.API_OVR.pop('t-hand')
        self.assertEqual(z['v'], 'Skip')
    def test_verified_downgrade_caps_score_band(self):
        S.OVR['t-band'] = dict(functions=['review_mgmt'], verdict='Watch', audited='2026-12-03', audit_note='x'); self._api('t-band')
        S.OVR['t-band2'] = dict(functions=['review_mgmt'], verdict='Skip', audited='2026-12-03', audit_note='x'); self._api('t-band2')
        try:
            w = S.score(self._good('t-band'), None, [], dt.date(2026, 12, 3)); k = S.score(self._good('t-band2'), None, [], dt.date(2026, 12, 3))
        finally:
            for x in ('t-band', 't-band2'): S.OVR.pop(x); S.API_OVR.pop(x)
        self.assertEqual((w['v'], k['v']), ('Watch', 'Skip'))
        self.assertLess(w['q'], S.BUY); self.assertLess(k['q'], S.WATCH)
    def test_catalog_order_has_no_verify(self):
        src = open(os.path.join(HERE, 'score_v8_2.py')).read()
        m = re.search(r"order = \{'Buy': 0[^}]*\}", src); self.assertIsNotNone(m); self.assertNotIn('Verify', m.group(0))

class Dossier(unittest.TestCase):
    """build_dossier.py pure parts (offline): limit classes, plain-English section, cache key, Markdown sections."""
    def test_limit_classes(self):
        import build_dossier as B
        self.assertEqual(B.classify_limit('Pin credits: 600 per month for 1 year'), 'expiring')
        self.assertEqual(B.classify_limit('AI credits (one-time; do not expire): 2,000'), 'one_time')
        self.assertEqual(B.classify_limit('Monthly review requests: 5,000'), 'recurring')
        self.assertEqual(B.classify_limit('30% instant, 70% unlocks on day 60'), 'delayed_unlock')
        self.assertEqual(B.classify_limit('Locations: 20'), 'capacity')
    def test_what_it_is_and_markdown(self):
        import build_dossier as B
        d = deal('t-dos', 'Rank Widget', 'seo rank tracker'); d['overview_text'] = 'Track local rankings daily TL;DR - Track 1,000 keywords on a Maps grid - Send white-label PDF reports Hey Sumo-lings! story'
        d['features'] = ['Locations', 'Locations', 'Daily Google Maps grid rank tracking for every location']
        d['attributes'] = {'best_for': ['Agencies'], 'alternative_to': ['BrightLocal']}
        w = B.what_it_is(d)
        self.assertTrue(w['summary']); self.assertEqual(len(w['tldr']), 2); self.assertNotIn('Locations', w['capabilities'][:1])
        self.assertEqual(w['best_for'], ['Agencies'])
        tr = B.tiers(d); self.assertEqual(tr[0]['limits'][0]['kind'], 'recurring')
        self.assertIn('[email redacted]', B.clean('mail me at someone@example.com'))

class Scorer(unittest.TestCase):
    def test_pending_is_not_an_api_status_and_never_buy_test(self):
        z = S.score(deal('t-pending'), None, [], dt.date(2026, 12, 2))
        self.assertTrue(z['api']['pending']); self.assertIsNone(z['api']['status'])
        self.assertNotIn(z['v'], ('Buy', 'Test', 'Verify'))     # 'Verify' no longer exists at all (NoVerify below)
        self.assertTrue(any('API verification pending' in w for w in z['why']))
    def test_override_no_api(self):
        S.API_OVR['t-none'] = dict(status='no_api', note='x', url='https://example.test/', verified_at='2026-12-02')
        try: z = S.score(deal('t-none'), None, [], dt.date(2026, 12, 2))
        finally: S.API_OVR.pop('t-none')
        self.assertEqual((z['api']['status'], z['api']['score'], z['api']['pending']), ('no_api', 0.0, False))
        self.assertEqual(z['api']['source'], 'https://example.test/')
    def test_cache_record_used_and_weight_flat_8(self):
        S.API_CACHE['t-cache'] = dict(api_status='api_and_mcp', api_unlock_idx=0, api_ltd_access='confirmed', api_source='https://v.test/docs', api_verified_at='2026-12-02', api_note='n')
        try: z = S.score(deal('t-cache'), None, [], dt.date(2026, 12, 2))
        finally: S.API_CACHE.pop('t-cache')
        self.assertEqual((z['api']['status'], z['api']['score']), ('api_and_mcp', 5.0))
        self.assertAlmostEqual(S.W_H90["API"] * .25 * 100, 8.0)   # recalibrated Dec 3 (was 15.0)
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
