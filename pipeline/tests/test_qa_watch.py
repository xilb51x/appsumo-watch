import csv, json, os, sys, tempfile, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import qa_watch as Q  # noqa: E402
import ncb_sync as S  # noqa: E402


def q(created, title, text, reply=None):
    return {'created': created, 'title': title, 'text': text, 'founder_replied': bool(reply), 'founder_reply': reply}


class Merge(unittest.TestCase):
    def test_keeps_only_api_or_credit_questions_and_answers_beat_waiting(self):
        first = Q.merge({}, [q('2026-12-10', 'Is there an API?', 'Need REST access'),
                             q('2026-12-10', 'Mobile app?', 'iOS soon?')], ['api'], '2026-12-10')
        self.assertEqual([w['title'] for w in first['waiting']], ['Is there an API?'])
        self.assertEqual(first['answered'], [])
        second = Q.merge(first, [q('2026-12-10', 'Is there an API?', 'Need REST access', 'Yes, on tier 2. Mail me at dev@vendor.example')],
                         ['api'], '2026-12-12')
        self.assertEqual(second['waiting'], [])
        self.assertEqual(second['answered'][0]['topic'], 'api')
        self.assertNotIn('@', second['answered'][0]['answer'])
        self.assertEqual(second['checked'], '2026-12-12')

    def test_credit_questions_are_tagged(self):
        st = Q.merge({}, [q('2026-12-11', 'Monthly credits', 'How many credits per month?', ' 500 a month ')], ['credits'], 'd')
        self.assertEqual(st['answered'][0]['topic'], 'credits')
        self.assertEqual(st['answered'][0]['answer'], '500 a month')


class WatchSet(unittest.TestCase):
    def test_open_live_buy_watch_deals_only_waiting_first(self):
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, 'v8.csv')
            cols = ['slug', 'v8_verdict', 'api_status', 'api_verify_state', 'credit_model']
            rows = [['a', 'Watch', 'no_api', 'verified', 'monthly_refill'],
                    ['b', 'Skip', 'no_api', 'verified', 'unclear_capacity'],
                    ['c', 'Buy', 'api', 'verified', 'unclear_capacity'],
                    ['d', 'Watch', 'api', 'verified', 'monthly_refill'],
                    ['e', 'Watch', 'no_api', 'verified', 'monthly_refill']]
            with open(path, 'w', newline='') as f:
                w = csv.writer(f); w.writerow(cols); w.writerows(rows)
            seen = {s: {'status': 'current'} for s in 'abcd'}
            seen['e'] = {'status': 'gone'}
            got = Q.watch_rows(path, seen)
            self.assertEqual(got, {'a': ['api'], 'c': ['credits']})
            state = {'a': {'checked': '2026-12-01'}, 'c': {'checked': '2026-12-14', 'waiting': [{'title': 'x'}]}}
            self.assertEqual(Q.pick(got, state, 5), ['c', 'a'])
            self.assertEqual(Q.pick(got, state, 1), ['c'])


class NcbColumn(unittest.TestCase):
    def test_qa_answers_json_is_compact_and_null_when_empty(self):
        self.assertIsNone(S.qa_answers_json(None))
        self.assertIsNone(S.qa_answers_json({'checked': 'd', 'answered': [], 'waiting': []}))
        qa = {'checked': '2026-12-12', 'answered': [{'created': 'c', 'title': 't', 'question': 'q', 'answer': 'see ops@x.example', 'topic': 'api'}] * 9,
              'waiting': []}
        body = json.loads(S.qa_answers_json(qa))
        self.assertEqual(len(body['answered']), 5)
        self.assertNotIn('@', json.dumps(body))
        row = S.build_details('x', {}, {}, qa)
        self.assertIsNotNone(row['qa_answers_json'])


if __name__ == '__main__':
    unittest.main()
