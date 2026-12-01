"""Offline checks for one-slug investigate sync and the fetch gate. No network."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, 'pipeline'))
import ncb_sync as S  # noqa: E402

FIX = os.path.join(HERE, 'fixtures', 'data')
RUN = '46500000099'


def counts(ops, op='create'):
    return {t: sum(1 for o in ops if o['table'] == t and o['op'] == op) for t in S.TABLES}


class OnlySlug(unittest.TestCase):
    def test_investigate_updates_one_slug_and_records_done(self):
        copy = tempfile.mkdtemp(prefix='investigate-')
        try:
            shutil.copytree(FIX, copy, dirs_exist_ok=True)
            man_path = os.path.join(copy, 'shadow', 'latest-manifest.json')
            with open(man_path, encoding='utf-8') as f:
                manifest = json.load(f)
            manifest['run_id'] = RUN
            manifest['started_et'] = '2026-12-01T06:30:05-05:00'
            manifest['ended_et'] = '2026-12-01T06:30:40-05:00'
            with open(man_path, 'w', encoding='utf-8') as f:
                json.dump(manifest, f)
            state = S.apply_plan({}, S.plan_sync({}, S.load_snapshot(FIX)))
            ops = S.plan_sync(state, S.load_snapshot(copy, RUN), 'investigate', 'brainer')
        finally:
            shutil.rmtree(copy, ignore_errors=True)
        touched = set()
        for op in ops:
            fields = op.get('fields') or {}
            if fields.get('slug'):
                touched.add(fields['slug'])
            elif op['table'] != 'runs':
                touched.add(op['key'][0])
        self.assertEqual(touched, {'brainer'})
        self.assertEqual(counts(ops)['owned_tools'], 0)
        self.assertEqual(counts(ops)['runs'], 1)
        run = next(op for op in ops if op['table'] == 'runs')
        self.assertEqual(run['fields']['run_trigger'], 'investigate')
        done = [op for op in ops if op['table'] == 'events' and op['fields'].get('kind') == 'investigate_done']
        self.assertEqual(len(done), 1)
        self.assertEqual(done[0]['fields']['slug'], 'brainer')
        self.assertEqual(done[0]['fields']['new_value'], 'ok')
        self.assertEqual(done[0]['fields']['run_id'], RUN)

    def test_investigate_requires_a_known_slug(self):
        snap = S.load_snapshot(FIX)
        with self.assertRaises(SystemExit) as ctx:
            S.plan_sync({}, snap, 'investigate', None)
        self.assertEqual(ctx.exception.code, 2)
        with self.assertRaises(SystemExit) as bad:
            S.plan_sync({}, snap, 'investigate', 'no-such-deal')
        self.assertEqual(bad.exception.code, 2)
        with self.assertRaises(SystemExit) as shell:
            S.plan_sync({}, snap, 'investigate', 'brainer;rm')
        self.assertEqual(shell.exception.code, 2)

    def test_failed_marker_is_a_no_op_while_writes_are_off(self):
        env = os.environ.copy()
        env.pop('APPSUMO_NCB_WRITE', None)
        env['APPSUMO_NCB_WRITE'] = 'false'
        proc = subprocess.run(
            [sys.executable, os.path.join(ROOT, 'pipeline', 'ncb_sync.py'),
             '--record-event', 'investigate_failed', '--only-slug=brainer', '--run-id', '123'],
            capture_output=True, text=True, env=env)
        self.assertEqual(proc.returncode, 0)
        self.assertIn('APPSUMO_NCB_WRITE', proc.stderr)
        self.assertNotIn('NCB_SECRET_KEY=', proc.stderr)

    def test_fetch_refuses_a_bad_slug_without_a_url(self):
        env = os.environ.copy()
        env['INVESTIGATE_SLUG'] = 'brainer;rm'
        env['INVESTIGATE_OUT'] = os.path.join(ROOT, 'brainer;rm.json')
        proc = subprocess.run(
            [sys.executable, os.path.join(ROOT, 'pipeline', 'fetch_one_deal.py')],
            capture_output=True, text=True, env=env)
        self.assertEqual(proc.returncode, 2)
        self.assertIn('invalid slug', proc.stderr)
        self.assertNotIn('https://', proc.stderr)
        env['INVESTIGATE_SLUG'] = 'brainer'
        env.pop('INVESTIGATE_OUT', None)
        proc = subprocess.run(
            [sys.executable, os.path.join(ROOT, 'pipeline', 'fetch_one_deal.py')],
            capture_output=True, text=True, env=env)
        self.assertEqual(proc.returncode, 2)
        self.assertIn('invalid output path', proc.stderr)


if __name__ == '__main__':
    unittest.main()
