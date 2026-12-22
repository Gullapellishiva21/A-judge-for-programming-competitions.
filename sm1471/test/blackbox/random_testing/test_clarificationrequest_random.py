# Black-box testing, technique: random testing
# Tool: unittest (coverage.py for coverage). Function under test: submit_clarification, answer_clarification, list_clarifications in clarificationrequest.py
# Each test states its input and expected result; run to see the actual result.

import random
import unittest
from sm1471.clarificationrequest import submit_clarification, answer_clarification, list_clarifications, _is_text, _is_minute, STATUSES, MAX_QUESTION_LENGTH


def entry(id=1, team="red", problem="A", question="Is input sorted?", minute=5, status="open", answer=None, judge=None, answer_minute=None):
    return {"id": id, "team": team, "problem": problem, "question": question, "minute": minute,
            "status": status, "answer": answer, "judge": judge, "answer_minute": answer_minute}


def answered(id=1, team="red", problem="A", minute=5, answer="Yes", judge="judge1", answer_minute=9):
    return entry(id, team, problem, "Is input sorted?", minute, "answered", answer, judge, answer_minute)


def sub(requests=None, team="red", problem="A", question="Is input sorted?", minute=5):
    return submit_clarification([] if requests is None else requests, team, problem, question, minute)


def ans(requests=None, request_id=1, answer="Yes", judge="judge1", minute=9):
    return answer_clarification([entry()] if requests is None else requests, request_id, answer, judge, minute)


def ok(result):
    assert result[0] is True, result
    return result[1]


class TestRandom(unittest.TestCase):
    def test_rt_sequence_seed_1(self):
        rng = random.Random(1)
        requests = []
        teams = ['red', 'blue', 'green', 'gold']
        problems = ['A', 'B', 'C']
        for i in range(rng.randint(1, 15)):
            requests = ok(submit_clarification(requests, rng.choice(teams), rng.choice(problems), 'q%d' % i, rng.randint(0, 100)))
        self.assertEqual([e['id'] for e in requests], list(range(1, len(requests) + 1)))
        self.assertTrue(all(e['status'] == 'open' for e in requests))
        for _ in range(rng.randint(0, 10)):
            target = rng.choice(requests)
            result = answer_clarification(requests, target['id'], 'ans', 'judge', rng.randint(0, 120))
            if result[0]:
                requests = result[1]
        open_count = len(ok(list_clarifications(requests, status='open')))
        answered_count = len(ok(list_clarifications(requests, status='answered')))
        self.assertEqual(open_count + answered_count, len(requests))
        for e in requests:
            if e['status'] == 'answered':
                self.assertGreaterEqual(e['answer_minute'], e['minute'])

    def test_rt_sequence_seed_2(self):
        rng = random.Random(2)
        requests = []
        teams = ['red', 'blue', 'green', 'gold']
        problems = ['A', 'B', 'C']
        for i in range(rng.randint(1, 15)):
            requests = ok(submit_clarification(requests, rng.choice(teams), rng.choice(problems), 'q%d' % i, rng.randint(0, 100)))
        self.assertEqual([e['id'] for e in requests], list(range(1, len(requests) + 1)))
        self.assertTrue(all(e['status'] == 'open' for e in requests))
        for _ in range(rng.randint(0, 10)):
            target = rng.choice(requests)
            result = answer_clarification(requests, target['id'], 'ans', 'judge', rng.randint(0, 120))
            if result[0]:
                requests = result[1]
        open_count = len(ok(list_clarifications(requests, status='open')))
        answered_count = len(ok(list_clarifications(requests, status='answered')))
        self.assertEqual(open_count + answered_count, len(requests))
        for e in requests:
            if e['status'] == 'answered':
                self.assertGreaterEqual(e['answer_minute'], e['minute'])

    def test_rt_sequence_seed_3(self):
        rng = random.Random(3)
        requests = []
        teams = ['red', 'blue', 'green', 'gold']
        problems = ['A', 'B', 'C']
        for i in range(rng.randint(1, 15)):
            requests = ok(submit_clarification(requests, rng.choice(teams), rng.choice(problems), 'q%d' % i, rng.randint(0, 100)))
        self.assertEqual([e['id'] for e in requests], list(range(1, len(requests) + 1)))
        self.assertTrue(all(e['status'] == 'open' for e in requests))
        for _ in range(rng.randint(0, 10)):
            target = rng.choice(requests)
            result = answer_clarification(requests, target['id'], 'ans', 'judge', rng.randint(0, 120))
            if result[0]:
                requests = result[1]
        open_count = len(ok(list_clarifications(requests, status='open')))
        answered_count = len(ok(list_clarifications(requests, status='answered')))
        self.assertEqual(open_count + answered_count, len(requests))
        for e in requests:
            if e['status'] == 'answered':
                self.assertGreaterEqual(e['answer_minute'], e['minute'])

    def test_rt_sequence_seed_4(self):
        rng = random.Random(4)
        requests = []
        teams = ['red', 'blue', 'green', 'gold']
        problems = ['A', 'B', 'C']
        for i in range(rng.randint(1, 15)):
            requests = ok(submit_clarification(requests, rng.choice(teams), rng.choice(problems), 'q%d' % i, rng.randint(0, 100)))
        self.assertEqual([e['id'] for e in requests], list(range(1, len(requests) + 1)))
        self.assertTrue(all(e['status'] == 'open' for e in requests))
        for _ in range(rng.randint(0, 10)):
            target = rng.choice(requests)
            result = answer_clarification(requests, target['id'], 'ans', 'judge', rng.randint(0, 120))
            if result[0]:
                requests = result[1]
        open_count = len(ok(list_clarifications(requests, status='open')))
        answered_count = len(ok(list_clarifications(requests, status='answered')))
        self.assertEqual(open_count + answered_count, len(requests))
        for e in requests:
            if e['status'] == 'answered':
                self.assertGreaterEqual(e['answer_minute'], e['minute'])

    def test_rt_sequence_seed_5(self):
        rng = random.Random(5)
        requests = []
        teams = ['red', 'blue', 'green', 'gold']
        problems = ['A', 'B', 'C']
        for i in range(rng.randint(1, 15)):
            requests = ok(submit_clarification(requests, rng.choice(teams), rng.choice(problems), 'q%d' % i, rng.randint(0, 100)))
        self.assertEqual([e['id'] for e in requests], list(range(1, len(requests) + 1)))
        self.assertTrue(all(e['status'] == 'open' for e in requests))
        for _ in range(rng.randint(0, 10)):
            target = rng.choice(requests)
            result = answer_clarification(requests, target['id'], 'ans', 'judge', rng.randint(0, 120))
            if result[0]:
                requests = result[1]
        open_count = len(ok(list_clarifications(requests, status='open')))
        answered_count = len(ok(list_clarifications(requests, status='answered')))
        self.assertEqual(open_count + answered_count, len(requests))
        for e in requests:
            if e['status'] == 'answered':
                self.assertGreaterEqual(e['answer_minute'], e['minute'])

    def test_rt_sequence_seed_6(self):
        rng = random.Random(6)
        requests = []
        teams = ['red', 'blue', 'green', 'gold']
        problems = ['A', 'B', 'C']
        for i in range(rng.randint(1, 15)):
            requests = ok(submit_clarification(requests, rng.choice(teams), rng.choice(problems), 'q%d' % i, rng.randint(0, 100)))
        self.assertEqual([e['id'] for e in requests], list(range(1, len(requests) + 1)))
        self.assertTrue(all(e['status'] == 'open' for e in requests))
        for _ in range(rng.randint(0, 10)):
            target = rng.choice(requests)
            result = answer_clarification(requests, target['id'], 'ans', 'judge', rng.randint(0, 120))
            if result[0]:
                requests = result[1]
        open_count = len(ok(list_clarifications(requests, status='open')))
        answered_count = len(ok(list_clarifications(requests, status='answered')))
        self.assertEqual(open_count + answered_count, len(requests))
        for e in requests:
            if e['status'] == 'answered':
                self.assertGreaterEqual(e['answer_minute'], e['minute'])

    def test_rt_sequence_seed_7(self):
        rng = random.Random(7)
        requests = []
        teams = ['red', 'blue', 'green', 'gold']
        problems = ['A', 'B', 'C']
        for i in range(rng.randint(1, 15)):
            requests = ok(submit_clarification(requests, rng.choice(teams), rng.choice(problems), 'q%d' % i, rng.randint(0, 100)))
        self.assertEqual([e['id'] for e in requests], list(range(1, len(requests) + 1)))
        self.assertTrue(all(e['status'] == 'open' for e in requests))
        for _ in range(rng.randint(0, 10)):
            target = rng.choice(requests)
            result = answer_clarification(requests, target['id'], 'ans', 'judge', rng.randint(0, 120))
            if result[0]:
                requests = result[1]
        open_count = len(ok(list_clarifications(requests, status='open')))
        answered_count = len(ok(list_clarifications(requests, status='answered')))
        self.assertEqual(open_count + answered_count, len(requests))
        for e in requests:
            if e['status'] == 'answered':
                self.assertGreaterEqual(e['answer_minute'], e['minute'])

    def test_rt_sequence_seed_8(self):
        rng = random.Random(8)
        requests = []
        teams = ['red', 'blue', 'green', 'gold']
        problems = ['A', 'B', 'C']
        for i in range(rng.randint(1, 15)):
            requests = ok(submit_clarification(requests, rng.choice(teams), rng.choice(problems), 'q%d' % i, rng.randint(0, 100)))
        self.assertEqual([e['id'] for e in requests], list(range(1, len(requests) + 1)))
        self.assertTrue(all(e['status'] == 'open' for e in requests))
        for _ in range(rng.randint(0, 10)):
            target = rng.choice(requests)
            result = answer_clarification(requests, target['id'], 'ans', 'judge', rng.randint(0, 120))
            if result[0]:
                requests = result[1]
        open_count = len(ok(list_clarifications(requests, status='open')))
        answered_count = len(ok(list_clarifications(requests, status='answered')))
        self.assertEqual(open_count + answered_count, len(requests))
        for e in requests:
            if e['status'] == 'answered':
                self.assertGreaterEqual(e['answer_minute'], e['minute'])

    def test_rt_sequence_seed_9(self):
        rng = random.Random(9)
        requests = []
        teams = ['red', 'blue', 'green', 'gold']
        problems = ['A', 'B', 'C']
        for i in range(rng.randint(1, 15)):
            requests = ok(submit_clarification(requests, rng.choice(teams), rng.choice(problems), 'q%d' % i, rng.randint(0, 100)))
        self.assertEqual([e['id'] for e in requests], list(range(1, len(requests) + 1)))
        self.assertTrue(all(e['status'] == 'open' for e in requests))
        for _ in range(rng.randint(0, 10)):
            target = rng.choice(requests)
            result = answer_clarification(requests, target['id'], 'ans', 'judge', rng.randint(0, 120))
            if result[0]:
                requests = result[1]
        open_count = len(ok(list_clarifications(requests, status='open')))
        answered_count = len(ok(list_clarifications(requests, status='answered')))
        self.assertEqual(open_count + answered_count, len(requests))
        for e in requests:
            if e['status'] == 'answered':
                self.assertGreaterEqual(e['answer_minute'], e['minute'])

    def test_rt_sequence_seed_10(self):
        rng = random.Random(10)
        requests = []
        teams = ['red', 'blue', 'green', 'gold']
        problems = ['A', 'B', 'C']
        for i in range(rng.randint(1, 15)):
            requests = ok(submit_clarification(requests, rng.choice(teams), rng.choice(problems), 'q%d' % i, rng.randint(0, 100)))
        self.assertEqual([e['id'] for e in requests], list(range(1, len(requests) + 1)))
        self.assertTrue(all(e['status'] == 'open' for e in requests))
        for _ in range(rng.randint(0, 10)):
            target = rng.choice(requests)
            result = answer_clarification(requests, target['id'], 'ans', 'judge', rng.randint(0, 120))
            if result[0]:
                requests = result[1]
        open_count = len(ok(list_clarifications(requests, status='open')))
        answered_count = len(ok(list_clarifications(requests, status='answered')))
        self.assertEqual(open_count + answered_count, len(requests))
        for e in requests:
            if e['status'] == 'answered':
                self.assertGreaterEqual(e['answer_minute'], e['minute'])

    def test_rt_sequence_seed_11(self):
        rng = random.Random(11)
        requests = []
        teams = ['red', 'blue', 'green', 'gold']
        problems = ['A', 'B', 'C']
        for i in range(rng.randint(1, 15)):
            requests = ok(submit_clarification(requests, rng.choice(teams), rng.choice(problems), 'q%d' % i, rng.randint(0, 100)))
        self.assertEqual([e['id'] for e in requests], list(range(1, len(requests) + 1)))
        self.assertTrue(all(e['status'] == 'open' for e in requests))
        for _ in range(rng.randint(0, 10)):
            target = rng.choice(requests)
            result = answer_clarification(requests, target['id'], 'ans', 'judge', rng.randint(0, 120))
            if result[0]:
                requests = result[1]
        open_count = len(ok(list_clarifications(requests, status='open')))
        answered_count = len(ok(list_clarifications(requests, status='answered')))
        self.assertEqual(open_count + answered_count, len(requests))
        for e in requests:
            if e['status'] == 'answered':
                self.assertGreaterEqual(e['answer_minute'], e['minute'])

    def test_rt_sequence_seed_12(self):
        rng = random.Random(12)
        requests = []
        teams = ['red', 'blue', 'green', 'gold']
        problems = ['A', 'B', 'C']
        for i in range(rng.randint(1, 15)):
            requests = ok(submit_clarification(requests, rng.choice(teams), rng.choice(problems), 'q%d' % i, rng.randint(0, 100)))
        self.assertEqual([e['id'] for e in requests], list(range(1, len(requests) + 1)))
        self.assertTrue(all(e['status'] == 'open' for e in requests))
        for _ in range(rng.randint(0, 10)):
            target = rng.choice(requests)
            result = answer_clarification(requests, target['id'], 'ans', 'judge', rng.randint(0, 120))
            if result[0]:
                requests = result[1]
        open_count = len(ok(list_clarifications(requests, status='open')))
        answered_count = len(ok(list_clarifications(requests, status='answered')))
        self.assertEqual(open_count + answered_count, len(requests))
        for e in requests:
            if e['status'] == 'answered':
                self.assertGreaterEqual(e['answer_minute'], e['minute'])

    def test_rt_inputs_not_changed_seed_1(self):
        rng = random.Random(1)
        requests = []
        for i in range(rng.randint(1, 8)):
            requests = ok(submit_clarification(requests, 'team%d' % rng.randint(1, 3), 'P', 'q', i))
        snapshot = [dict(e) for e in requests]
        submit_clarification(requests, 'x', 'y', 'z', 1)
        answer_clarification(requests, rng.randint(1, len(requests)), 'a', 'j', 500)
        list_clarifications(requests, status='open', team='team1')
        self.assertEqual(requests, snapshot)

    def test_rt_inputs_not_changed_seed_2(self):
        rng = random.Random(2)
        requests = []
        for i in range(rng.randint(1, 8)):
            requests = ok(submit_clarification(requests, 'team%d' % rng.randint(1, 3), 'P', 'q', i))
        snapshot = [dict(e) for e in requests]
        submit_clarification(requests, 'x', 'y', 'z', 1)
        answer_clarification(requests, rng.randint(1, len(requests)), 'a', 'j', 500)
        list_clarifications(requests, status='open', team='team1')
        self.assertEqual(requests, snapshot)

    def test_rt_inputs_not_changed_seed_3(self):
        rng = random.Random(3)
        requests = []
        for i in range(rng.randint(1, 8)):
            requests = ok(submit_clarification(requests, 'team%d' % rng.randint(1, 3), 'P', 'q', i))
        snapshot = [dict(e) for e in requests]
        submit_clarification(requests, 'x', 'y', 'z', 1)
        answer_clarification(requests, rng.randint(1, len(requests)), 'a', 'j', 500)
        list_clarifications(requests, status='open', team='team1')
        self.assertEqual(requests, snapshot)

    def test_rt_inputs_not_changed_seed_4(self):
        rng = random.Random(4)
        requests = []
        for i in range(rng.randint(1, 8)):
            requests = ok(submit_clarification(requests, 'team%d' % rng.randint(1, 3), 'P', 'q', i))
        snapshot = [dict(e) for e in requests]
        submit_clarification(requests, 'x', 'y', 'z', 1)
        answer_clarification(requests, rng.randint(1, len(requests)), 'a', 'j', 500)
        list_clarifications(requests, status='open', team='team1')
        self.assertEqual(requests, snapshot)

    def test_rt_inputs_not_changed_seed_5(self):
        rng = random.Random(5)
        requests = []
        for i in range(rng.randint(1, 8)):
            requests = ok(submit_clarification(requests, 'team%d' % rng.randint(1, 3), 'P', 'q', i))
        snapshot = [dict(e) for e in requests]
        submit_clarification(requests, 'x', 'y', 'z', 1)
        answer_clarification(requests, rng.randint(1, len(requests)), 'a', 'j', 500)
        list_clarifications(requests, status='open', team='team1')
        self.assertEqual(requests, snapshot)

    def test_rt_inputs_not_changed_seed_6(self):
        rng = random.Random(6)
        requests = []
        for i in range(rng.randint(1, 8)):
            requests = ok(submit_clarification(requests, 'team%d' % rng.randint(1, 3), 'P', 'q', i))
        snapshot = [dict(e) for e in requests]
        submit_clarification(requests, 'x', 'y', 'z', 1)
        answer_clarification(requests, rng.randint(1, len(requests)), 'a', 'j', 500)
        list_clarifications(requests, status='open', team='team1')
        self.assertEqual(requests, snapshot)

    def test_rt_filters_match_manual_seed_1(self):
        rng = random.Random(1)
        requests = []
        for i in range(12):
            requests = ok(submit_clarification(requests, rng.choice(['red', 'blue']), rng.choice(['A', 'B']), 'q', i))
        for t in (None, 'red', 'blue'):
            for p in (None, 'A', 'B'):
                expected = [e for e in requests if (t is None or e['team'] == t) and (p is None or e['problem'] == p)]
                self.assertEqual(list_clarifications(requests, team=t, problem=p), (True, expected))

    def test_rt_filters_match_manual_seed_2(self):
        rng = random.Random(2)
        requests = []
        for i in range(12):
            requests = ok(submit_clarification(requests, rng.choice(['red', 'blue']), rng.choice(['A', 'B']), 'q', i))
        for t in (None, 'red', 'blue'):
            for p in (None, 'A', 'B'):
                expected = [e for e in requests if (t is None or e['team'] == t) and (p is None or e['problem'] == p)]
                self.assertEqual(list_clarifications(requests, team=t, problem=p), (True, expected))

    def test_rt_filters_match_manual_seed_3(self):
        rng = random.Random(3)
        requests = []
        for i in range(12):
            requests = ok(submit_clarification(requests, rng.choice(['red', 'blue']), rng.choice(['A', 'B']), 'q', i))
        for t in (None, 'red', 'blue'):
            for p in (None, 'A', 'B'):
                expected = [e for e in requests if (t is None or e['team'] == t) and (p is None or e['problem'] == p)]
                self.assertEqual(list_clarifications(requests, team=t, problem=p), (True, expected))

    def test_rt_filters_match_manual_seed_4(self):
        rng = random.Random(4)
        requests = []
        for i in range(12):
            requests = ok(submit_clarification(requests, rng.choice(['red', 'blue']), rng.choice(['A', 'B']), 'q', i))
        for t in (None, 'red', 'blue'):
            for p in (None, 'A', 'B'):
                expected = [e for e in requests if (t is None or e['team'] == t) and (p is None or e['problem'] == p)]
                self.assertEqual(list_clarifications(requests, team=t, problem=p), (True, expected))

    def test_rt_filters_match_manual_seed_5(self):
        rng = random.Random(5)
        requests = []
        for i in range(12):
            requests = ok(submit_clarification(requests, rng.choice(['red', 'blue']), rng.choice(['A', 'B']), 'q', i))
        for t in (None, 'red', 'blue'):
            for p in (None, 'A', 'B'):
                expected = [e for e in requests if (t is None or e['team'] == t) and (p is None or e['problem'] == p)]
                self.assertEqual(list_clarifications(requests, team=t, problem=p), (True, expected))

    def test_rt_filters_match_manual_seed_6(self):
        rng = random.Random(6)
        requests = []
        for i in range(12):
            requests = ok(submit_clarification(requests, rng.choice(['red', 'blue']), rng.choice(['A', 'B']), 'q', i))
        for t in (None, 'red', 'blue'):
            for p in (None, 'A', 'B'):
                expected = [e for e in requests if (t is None or e['team'] == t) and (p is None or e['problem'] == p)]
                self.assertEqual(list_clarifications(requests, team=t, problem=p), (True, expected))

    def test_rt_random_invalid_values_seed_1(self):
        rng = random.Random(1)
        junk = [None, 5, 1.5, True, [], {}, '', '   ', ('a',)]
        for _ in range(20):
            bad = rng.choice(junk)
            self.assertFalse(submit_clarification([], bad, 'A', 'q', 1)[0])
            self.assertFalse(submit_clarification([], 'red', bad, 'q', 1)[0])
            self.assertFalse(submit_clarification([], 'red', 'A', bad, 1)[0])
            self.assertFalse(answer_clarification([entry()], 1, bad, 'j', 9)[0])
            self.assertFalse(answer_clarification([entry()], 1, 'a', bad, 9)[0])

    def test_rt_random_invalid_values_seed_2(self):
        rng = random.Random(2)
        junk = [None, 5, 1.5, True, [], {}, '', '   ', ('a',)]
        for _ in range(20):
            bad = rng.choice(junk)
            self.assertFalse(submit_clarification([], bad, 'A', 'q', 1)[0])
            self.assertFalse(submit_clarification([], 'red', bad, 'q', 1)[0])
            self.assertFalse(submit_clarification([], 'red', 'A', bad, 1)[0])
            self.assertFalse(answer_clarification([entry()], 1, bad, 'j', 9)[0])
            self.assertFalse(answer_clarification([entry()], 1, 'a', bad, 9)[0])

    def test_rt_random_invalid_values_seed_3(self):
        rng = random.Random(3)
        junk = [None, 5, 1.5, True, [], {}, '', '   ', ('a',)]
        for _ in range(20):
            bad = rng.choice(junk)
            self.assertFalse(submit_clarification([], bad, 'A', 'q', 1)[0])
            self.assertFalse(submit_clarification([], 'red', bad, 'q', 1)[0])
            self.assertFalse(submit_clarification([], 'red', 'A', bad, 1)[0])
            self.assertFalse(answer_clarification([entry()], 1, bad, 'j', 9)[0])
            self.assertFalse(answer_clarification([entry()], 1, 'a', bad, 9)[0])

    def test_rt_random_invalid_values_seed_4(self):
        rng = random.Random(4)
        junk = [None, 5, 1.5, True, [], {}, '', '   ', ('a',)]
        for _ in range(20):
            bad = rng.choice(junk)
            self.assertFalse(submit_clarification([], bad, 'A', 'q', 1)[0])
            self.assertFalse(submit_clarification([], 'red', bad, 'q', 1)[0])
            self.assertFalse(submit_clarification([], 'red', 'A', bad, 1)[0])
            self.assertFalse(answer_clarification([entry()], 1, bad, 'j', 9)[0])
            self.assertFalse(answer_clarification([entry()], 1, 'a', bad, 9)[0])

    def test_rt_random_invalid_values_seed_5(self):
        rng = random.Random(5)
        junk = [None, 5, 1.5, True, [], {}, '', '   ', ('a',)]
        for _ in range(20):
            bad = rng.choice(junk)
            self.assertFalse(submit_clarification([], bad, 'A', 'q', 1)[0])
            self.assertFalse(submit_clarification([], 'red', bad, 'q', 1)[0])
            self.assertFalse(submit_clarification([], 'red', 'A', bad, 1)[0])
            self.assertFalse(answer_clarification([entry()], 1, bad, 'j', 9)[0])
            self.assertFalse(answer_clarification([entry()], 1, 'a', bad, 9)[0])

    def test_rt_random_invalid_values_seed_6(self):
        rng = random.Random(6)
        junk = [None, 5, 1.5, True, [], {}, '', '   ', ('a',)]
        for _ in range(20):
            bad = rng.choice(junk)
            self.assertFalse(submit_clarification([], bad, 'A', 'q', 1)[0])
            self.assertFalse(submit_clarification([], 'red', bad, 'q', 1)[0])
            self.assertFalse(submit_clarification([], 'red', 'A', bad, 1)[0])
            self.assertFalse(answer_clarification([entry()], 1, bad, 'j', 9)[0])
            self.assertFalse(answer_clarification([entry()], 1, 'a', bad, 9)[0])

    def test_rt_random_bad_containers(self):
        rng = random.Random(11)
        junk = [None, 'abc', 5, (), {}, 1.5]
        for _ in range(20):
            bad = rng.choice(junk)
            self.assertEqual(submit_clarification(bad, 'r', 'A', 'q', 1), (False, 'Invalid requests'))
            self.assertEqual(answer_clarification(bad, 1, 'a', 'j', 1), (False, 'Invalid requests'))
            self.assertEqual(list_clarifications(bad), (False, 'Invalid requests'))

    def test_rt_random_bad_request_ids(self):
        rng = random.Random(12)
        junk = [None, 'x', 1.5, True, False, [], {}]
        for _ in range(20):
            self.assertEqual(ans(request_id=rng.choice(junk)), (False, 'Invalid request id'))

    def test_rt_random_bad_statuses(self):
        rng = random.Random(13)
        junk = ['x', 'OPEN', '', 5, True, 'closed', [], 'answered ']
        for _ in range(20):
            self.assertEqual(list_clarifications([entry()], status=rng.choice(junk)), (False, 'Invalid status'))

    def test_rt_random_questions_lengths(self):
        rng = random.Random(99)
        for _ in range(40):
            length = rng.randint(1, 700)
            result = sub(question='q' * length)
            self.assertEqual(result[0], length <= 500)

    def test_rt_random_minutes(self):
        rng = random.Random(7)
        for _ in range(40):
            minute = rng.randint(-20, 20)
            self.assertEqual(sub(minute=minute)[0], minute >= 0)

    def test_rt_random_answer_minutes(self):
        rng = random.Random(8)
        for _ in range(40):
            minute = rng.randint(-5, 15)
            result = ans([entry(minute=5)], minute=minute)
            self.assertEqual(result[0], minute >= 5)

    def test_rt_random_ids(self):
        rng = random.Random(3)
        data = [entry(1), entry(2), entry(3)]
        for _ in range(30):
            rid = rng.randint(-3, 8)
            result = ans(data, request_id=rid)
            self.assertEqual(result[0], rid in (1, 2, 3))

