"""Offline tests for the three hard gates (AI key cost, feature/plan lock, owned overlap) added Dec 4 2026. No network, no AI, no dependency on the box's capabilities.csv.
Run: python3 test_gates_v8_2.py   (also run test_v8.py and test_v8_2.py)
Why: Structura was bought as Test 75.3 although its lifetime deal is BYOK-only (needs a separately billed Claude/OpenAI/Gemini API key) and its Assistant access is Cloud-plan only."""
import copy, datetime as dt, json, os, sys, tempfile, unittest
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
os.environ.setdefault('APPSUMO_API_CACHE', os.path.join(tempfile.gettempdir(), 'no-such-api-cache.json'))
os.environ.setdefault('APPSUMO_GATES_CACHE', os.path.join(tempfile.gettempdir(), 'no-such-gates-cache.json'))
import cost_lock_gates as G
import overrides_gates_v8_2 as GO
import score_v8_2 as S
import verify_api as V
import verify_deal as VD
import build_dossier as BD
V.resolves = lambda h: False
TODAY = dt.date(2026, 12, 4)
ORDER = ['Skip', 'Watch', 'Test', 'Buy']

def parts(*texts): return [('overview', t) for t in texts]
def gate(ai='included', locks=(), overlap='none', pending=(), included=True, tools=(), usage=(), better=False):
    return dict(ai=dict(value=ai, providers=['openai', 'anthropic'], included_credits=included), locks=list(locks), overlap=dict(level=overlap, tools=list(tools), clearly_better=better),
                pending=list(pending), usage_costs=list(usage))
def lock(feature='api', kind='other_plan', core=True, plan='Cloud'): return dict(feature=feature, core=core, kind=kind, plan=plan, price=None, quote='q', source='s')

class Detectors(unittest.TestCase):
    def test_byok_required(self):
        r = G.detect_ai_key(parts('Structura runs the pipeline with your own AI key and no markup. Add your OpenAI, Claude or Gemini API key in Settings.'))
        self.assertEqual(r['value'], 'byok_required'); self.assertTrue(r['definitive']); self.assertIn('openai', r['providers'])
    def test_included_credits(self):
        self.assertEqual(G.detect_ai_key(parts('Includes 500 AI credits per month for writing and images.'))['value'], 'included')
    def test_no_ai_is_none_needed(self):
        r = G.detect_ai_key(parts('A simple QR code generator with folders and analytics.')); self.assertEqual(r['value'], 'none_needed')
    def test_ai_but_silent_is_pending_not_unknown(self):
        r = G.detect_ai_key(parts('An AI-powered assistant that writes great copy for your brand.'))
        self.assertIn(r['value'], ('pending', 'included')); self.assertNotEqual(r['value'], 'unknown')
    def test_values_are_the_four_plus_pending(self):
        self.assertEqual(G.AI_KEY_VALUES, ('included', 'byok_required', 'byok_optional', 'none_needed'))
    def test_own_api_key_phrase_is_not_an_api_lock(self):
        self.assertEqual(G._feature_of('AI image generation with your API key')[0] not in ('api',), True)
    def test_plan_lock_text_other_plan(self):
        d = dict(url='u', overview_text='Video renders on our cloud and needs a Cloud subscription.', plans=[])
        locks = G.detect_plan_lock(G.vendor_parts(d), [], [], 'u')
        self.assertTrue(any(l['kind'] == 'other_plan' for l in locks), locks)

class Apply(unittest.TestCase):
    def test_clean_deal_passes(self):
        r = G.apply_gates(gate(), dict(potential=4, gap=5)); self.assertIsNone(r['cap']); self.assertTrue(r['passed']); self.assertEqual(r['status'], 'verified')
    def test_byok_required_caps_at_watch(self):
        r = G.apply_gates(gate('byok_required', included=False), dict(potential=4, gap=4))
        self.assertEqual(r['cap'], 'Watch'); self.assertIn("API key you don't have", r['reasons'][0])
    def test_byok_no_other_value_is_skip(self):
        for ctx in (dict(potential=2, gap=5), dict(potential=4, gap=2)):
            self.assertEqual(G.apply_gates(gate('byok_required', included=False), ctx)['cap'], 'Skip')
    def test_byok_optional_is_a_flag_only(self):
        r = G.apply_gates(gate('byok_optional'), dict(potential=4, gap=5)); self.assertIsNone(r['cap']); self.assertTrue(r['flags'])
    def test_core_other_plan_lock_caps_watch(self):
        for kind in ('other_plan', 'not_in_ltd'):
            r = G.apply_gates(gate(locks=[lock(kind=kind)]), dict(potential=4, gap=5)); self.assertEqual(r['cap'], 'Watch', kind)
    def test_ltd_tier_and_noncore_locks_do_not_cap(self):
        self.assertIsNone(G.apply_gates(gate(locks=[lock(kind='ltd_tier', plan='Tier 3')]), dict(potential=4, gap=5))['cap'])
        self.assertIsNone(G.apply_gates(gate(locks=[lock('video', core=False)]), dict(potential=4, gap=5))['cap'])
        self.assertIsNone(G.apply_gates(gate(locks=[lock('mcp', kind='not_live')]), dict(potential=4, gap=5))['cap'])
    def test_heavy_overlap_caps_unless_clearly_better(self):
        self.assertEqual(G.apply_gates(gate(overlap='heavy', tools=['GetGenie']), dict(potential=4, gap=1.2))['cap'], 'Watch')
        self.assertIsNone(G.apply_gates(gate(overlap='heavy', tools=['GetGenie'], better=True), dict(potential=4, gap=1.2))['cap'])
    def test_partial_overlap_is_a_flag(self):
        r = G.apply_gates(gate(overlap='partial', tools=['GetGenie']), dict(potential=4, gap=3)); self.assertIsNone(r['cap']); self.assertIn('GetGenie', ' '.join(r['flags']))
    def test_pending_gate_caps_at_watch(self):
        r = G.apply_gates(gate('pending', pending=['ai_key_requirement not resolved']), dict(potential=4, gap=5)); self.assertEqual(r['cap'], 'Watch'); self.assertEqual(r['status'], 'pending')

class Resolve(unittest.TestCase):
    def test_override_beats_text_and_never_pending(self):
        d = dict(url='u', overview_text='A tool.', plans=[])
        r = G.resolve(d, 'x', [], [], dict(ai_key_requirement='byok_required', ai_key_providers=['openai'], locks=[], lock_source='s', ai_source='s', verified_at='2026-12-04'))
        self.assertEqual(r['ai']['value'], 'byok_required'); self.assertEqual(r['pending'], [])
    def test_text_only_without_vendor_check_is_pending_for_locks(self):
        d = dict(url='u', overview_text='A simple QR code generator.', plans=[], name='QR')
        r = G.resolve(d, 'x', [], [], None, None); self.assertTrue(r['pending'])
    def test_bad_values_rejected(self):
        with self.assertRaises(ValueError): G.resolve(dict(url='u', plans=[]), 'x', [], [], dict(ai_key_requirement='unknown', locks=[]))
    def test_every_override_is_complete(self):
        self.assertGreaterEqual(len(GO.GATE_OVR), 7)
        for slug, o in GO.GATE_OVR.items():
            self.assertIn(o['ai_key_requirement'], G.AI_KEY_VALUES, slug)
            self.assertTrue(o['ai_quote'] and o['ai_source'] and o['lock_source'] and o['verified_at'], slug)
            for l in o['locks']: self.assertIn(l['kind'], G.LOCK_KINDS, slug); self.assertTrue(l['quote'] and l['source'], slug)

class Structura(unittest.TestCase):
    """The deal that slipped through: it must never come out better than Watch."""
    def d(self): return json.load(open(os.path.join(HERE, 'fixtures', 'structura-2026-12-04.json'), encoding='utf-8'))
    def run_score(self, no_override=False):
        old = dict(S.GATE_OVR) if hasattr(S, 'GATE_OVR') else None
        if no_override: S.GATE_OVR.clear()
        try: return S.score(self.d(), None, [], TODAY)
        finally:
            if no_override: S.GATE_OVR.update(old)
    def test_with_verified_override(self):
        z = self.run_score(); g = z['gates']
        self.assertLessEqual(ORDER.index(z['v']), ORDER.index('Watch')); self.assertLessEqual(z['q'], 69.9)
        self.assertEqual(g['ai']['value'], 'byok_required'); self.assertEqual(g['cap'], 'Watch')
        self.assertTrue(any(l['feature'] == 'assistant_access' and l['kind'] == 'other_plan' for l in g['locks']))
        self.assertIn("API key you don't have", ' '.join(g['reasons'])); self.assertIn('Cloud', ' '.join(g['reasons']))
    def test_text_detector_alone_is_enough(self):
        """even with no hand-verified override, the AppSumo text says 'your own AI key' -> BYOK gate fires"""
        z = self.run_score(no_override=True)
        self.assertLessEqual(ORDER.index(z['v']), ORDER.index('Watch')); self.assertEqual(z['gates']['ai']['value'], 'byok_required')
    def test_csv_columns_present(self):
        z = self.run_score(); col = G.gate_columns(z['gates'], z['gates'])
        for k in ('ai_key_requirement', 'feature_plan_lock', 'overlap_level', 'overlap_tools', 'gate_status', 'gate_cap', 'gate_reasons'): self.assertIn(k, col)

class Verify(unittest.TestCase):
    def _av(self, gates):
        return VD.auto_verify(dict(name='W', card_description='seo tool', has_ended=False), prim='x', funcs=['x'], func_rx={}, strip=lambda x: x, body='', plans=[], api=dict(pending=False, status='api', basis='appsumo_tier', ltd='all'),
                              credit_model='recurring_monthly', confidence='Proven', n_reviews=50, rating=4.8, low_reviews=0, runtime='cloud', gap=5.0, owned_cov=[], deadline_dt=None, run_dt=None, verdict='Buy', gates=gates)
    def test_gate_hard_fail_in_verify_deal(self):
        r = self._av(dict(cap='Watch', reasons=["needs a separately billed OpenAI API key you don't have"], flags=[], status='verified', passed=False))
        self.assertTrue(any(h.startswith('gate:') for h in r['hard'])); self.assertLessEqual(ORDER.index(r['verdict']), ORDER.index('Watch'))
        r = self._av(dict(cap='Skip', reasons=['BYOK, no other value'], flags=[], status='verified', passed=False)); self.assertEqual(r['verdict'], 'Skip')
    def test_gate_pass_adds_check(self):
        r = self._av(dict(cap=None, reasons=[], flags=['usage cost: x'], status='verified', passed=True))
        self.assertTrue(any('gates passed' in c for c in r['checks'])); self.assertFalse(any(h.startswith('gate:') for h in r['hard']))
    def test_dossier_section_7(self):
        g = dict(ai=dict(value='byok_required', providers=['openai'], quote='your own AI key', source='u', note=''), locks=[lock('assistant_access')], overlap=dict(level='partial', tools=['GetGenie'], note=''),
                 usage_costs=['own API balance'], reasons=['needs key'], flags=[], status='verified', cap='Watch', lock_source='s')
        md = '\n'.join(BD.render_gates(g, None))
        for s in ('## 7. Hidden costs & plan locks', 'BYOK ONLY', 'assistant_access', 'Overlap with owned tools', 'own API balance', 'capped at **Watch**'): self.assertIn(s, md)

class Fixtures(unittest.TestCase):
    def test_scorer_is_deterministic_with_gates(self):
        d = json.load(open(os.path.join(HERE, 'fixtures', 'structura-2026-12-04.json'), encoding='utf-8'))
        a, b = S.score(copy.deepcopy(d), None, [], TODAY), S.score(copy.deepcopy(d), None, [], TODAY)
        self.assertEqual((a['v'], a['q'], a['gates']['reasons']), (b['v'], b['q'], b['gates']['reasons']))


class TestLoadGateCache(unittest.TestCase):
    def test_load_gate_cache_accepts_flat_and_records(self):
        rec = {'ai_key_requirement': 'included', 'ai_key_providers': [], 'locks': [], 'lock_basis': 'vendor_crawl', 'verified_at': '2026-12-05'}
        with tempfile.TemporaryDirectory() as d:
            flat = os.path.join(d, 'flat.json')
            wrapped = os.path.join(d, 'wrapped.json')
            json.dump({'mycatalog': rec, 'note': 'meta'}, open(flat, 'w'))
            json.dump({'records': {'mycatalog': rec}, 'generated_at': '2026-12-05'}, open(wrapped, 'w'))
            self.assertEqual(set(S._load_gate_cache(flat)), {'mycatalog'})
            self.assertEqual(set(S._load_gate_cache(wrapped)), {'mycatalog'})
            self.assertEqual(S._load_gate_cache(os.path.join(d, 'missing.json')), {})


class TestHttpsFirstCrawl(unittest.TestCase):
    class Fake:
        def __init__(self, codes):
            self.codes = codes
            self.got = []
        def get(self, url):
            self.got.append(url)
            code = self.codes[url] if url in self.codes else 404
            body = ('<html><body>' + 'pricing documentation faq ' * 40 + '</body></html>') if code == 200 else ''
            return dict(code=code, body=body, final=url)

    def test_http_vendor_url_prefers_https_when_http_is_500(self):
        F = self.Fake({'https://lunacal.ai/': 200, 'https://lunacal.ai/pricing': 200, 'http://lunacal.ai/': 500})
        pages = G.crawl_gate_pages('http://lunacal.ai', F)
        self.assertTrue(any(p['ok'] and p['url'].startswith('https://lunacal.ai') for p in pages))
        self.assertFalse(any(u.startswith('http://') for u in F.got))
        self.assertTrue(F.got[0].startswith('https://'))

    def test_falls_back_to_http_when_https_fails(self):
        F = self.Fake({'https://adaptlypost.com/': 500, 'http://adaptlypost.com/': 200, 'http://adaptlypost.com/pricing': 200})
        pages = G.crawl_gate_pages('http://adaptlypost.com', F)
        self.assertTrue(any(u.startswith('https://') for u in F.got))
        self.assertTrue(any(p['ok'] and p['url'].startswith('http://adaptlypost.com') for p in pages))

if __name__ == '__main__': unittest.main(verbosity=2)
