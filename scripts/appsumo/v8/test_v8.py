"""Offline unit tests for the v8.1 scorer (no network, no AI, no box paths). Run: python3 test_v8.py"""
import ast, csv, datetime as dt, os, sys, tempfile, unittest
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import score_v8 as S

def deal(slug, extra=''):
    return {'slug': slug, 'name': 'Widget Render API', 'card_description': 'Render images and PDFs from templates via REST API. ' + extra,
            'overview_text': 'Generate images with our REST API and webhooks. Monthly credits refill.',
            'plans': [{'name': 'Tier 1', 'price': 59, 'tier': 1, 'limits': ['API: Yes', 'Monthly credits: 1,000']},
                      {'name': 'Tier 2', 'price': 118, 'tier': 2, 'limits': ['API: Yes', 'Monthly credits: 5,000', 'White-label: Yes']}],
            'review_count': 60, 'average_rating': 4.8, 'refundable_days': 60, 'vendor': {'founded_at': '2019-01-01'}}

class RuntimeLabelOnly(unittest.TestCase):
    def test_flag_on(self):
        self.assertTrue(S.RUNTIME_LABEL_ONLY)
    def test_runtime_never_changes_score_or_verdict(self):
        try:
            S.OVR['t-local'] = dict(runtime='local_only'); S.OVR['t-ext'] = dict(runtime='browser_extension'); S.OVR['t-hyb'] = dict(runtime='hybrid'); S.OVR['t-cloud'] = dict(runtime='cloud')
            today = dt.date(2026, 12, 1)
            z = {k: S.score(deal(k), None, [], today) for k in ('t-local', 't-ext', 't-hyb', 't-cloud')}
            for k in ('t-local', 't-ext', 't-hyb'):
                self.assertEqual(z[k]['q'], z['t-cloud']['q'], k)
                self.assertEqual(z[k]['v'], z['t-cloud']['v'], k)
                self.assertEqual(z[k]['L'], z['t-cloud']['L'], k)
            self.assertEqual(z['t-local']['runtime_model'], 'local_only')
            self.assertTrue(any('LABEL runtime local_only' in w for w in z['t-local']['why']))
            self.assertFalse(any(w.startswith('cap->Skip: runtime') for w in z['t-local']['why']))
        finally:
            for k in ('t-local', 't-ext', 't-hyb', 't-cloud'): S.OVR.pop(k, None)

class Determinism(unittest.TestCase):
    def test_conflict_flags_sorted(self):
        d = deal('t-conf', 'We do not have an API yet. Webhooks are not available. API docs here. Webhooks via Zapier.')
        z = S.score(d, None, [], dt.date(2026, 12, 1))
        for w in z['why']:
            if w.startswith('FLAG route evidence conflicts: '):
                ks = w.split(': ', 1)[1].split(',')
                self.assertEqual(ks, sorted(ks))

class InactiveOwnedExcluded(unittest.TestCase):
    def test_inactive_rows_excluded_from_overlap_and_owned(self):
        cols = ['name', 'tier_owned', 'plan_limits', 'key_features', 'gotchas', 'verification', 'capability_pool', 'usefulness_rerated', 'appsumo_url']
        rows = [dict(name='LiveTool', tier_owned='T1', plan_limits='', key_features='render api images', gotchas='', verification='ok', capability_pool='', usefulness_rerated='4', appsumo_url='https://appsumo.com/products/livetool/'),
                dict(name='DeadCode', tier_owned='T3', plan_limits='', key_features='render api images', gotchas='codes expired unactivated', verification='', capability_pool='', usefulness_rerated='3', appsumo_url='https://appsumo.com/products/deadcode/'),
                dict(name='NotMine', tier_owned='', plan_limits='', key_features='render api', gotchas='', verification='', capability_pool='', usefulness_rerated='Not owned', appsumo_url='https://appsumo.com/products/notmine/')]
        with tempfile.TemporaryDirectory() as td:
            with open(os.path.join(td, 'capabilities.csv'), 'w', newline='') as f:
                w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rows)
            old = S.A; S.A = td
            try:
                owned, dropped = S.load_owned(); slugs = S.owned_slugs()
            finally:
                S.A = old
        self.assertEqual(sorted(dropped), ['DeadCode', 'NotMine'])
        self.assertIn('LiveTool', [n for n, _ in owned]); self.assertNotIn('DeadCode', [n for n, _ in owned])
        self.assertEqual(slugs, {'livetool': 'LiveTool'})

class NoNetworkNoAI(unittest.TestCase):
    BANNED = {'socket', 'urllib', 'urllib.request', 'http', 'http.client', 'requests', 'httpx', 'aiohttp', 'subprocess', 'openai', 'anthropic', 'xai_sdk'}
    def test_imports(self):
        for fn in ('score_v8.py', 'taxonomy_v8.py', 'overrides_v8.py', 'make_backtest.py'):
            tree = ast.parse(open(os.path.join(HERE, fn)).read())
            for n in ast.walk(tree):
                names = [a.name for a in n.names] if isinstance(n, ast.Import) else [n.module or ''] if isinstance(n, ast.ImportFrom) else []
                for m in names: self.assertNotIn(m.split('.')[0], {b.split('.')[0] for b in self.BANNED}, f'{fn} imports {m}')
            src = open(os.path.join(HERE, fn)).read()
            for bad in ('api.x.ai', 'api.openai.com', 'api.anthropic.com', 'os.system('):
                self.assertNotIn(bad, src, f'{fn} contains {bad}')

class PerFunctionCap(unittest.TestCase):
    def test_fourth_tool_capped(self):
        rows = [dict(v='Buy', q=90 - i, primary_function='render_api', recommended_tier=('T1', 10), why=[]) for i in range(5)]
        S.per_function_cap(rows)
        self.assertEqual([r['v'] for r in rows], ['Buy', 'Buy', 'Buy', 'Watch', 'Watch'])

if __name__ == '__main__':
    unittest.main(verbosity=2)
