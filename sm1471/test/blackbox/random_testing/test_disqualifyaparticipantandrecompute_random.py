# Black-box testing, technique: random testing
# Tool: unittest (coverage.py for coverage). Function under test: disqualify_participant, recompute_rankings in disqualifyaparticipantandrecompute.py
# Each test states its input and expected result; run to see the actual result.

import random
import unittest
from sm1471.disqualifyaparticipantandrecompute import disqualify_participant, recompute_rankings, _check_standings, _check_disqualified, _is_text, _is_number, MAX_REASON_LENGTH


def row(team="red", solved=3, penalty=120):
    return {"team": team, "solved": solved, "penalty": penalty}


def dq(team="red", reason="cheating"):
    return {"team": team, "reason": reason}


def rk(rank, team, solved, penalty):
    return {"rank": rank, "team": team, "solved": solved, "penalty": penalty}


def table():
    return [row("red", 3, 100), row("blue", 3, 100), row("green", 2, 50)]


def ok(result):
    assert result[0] is True, result
    return result[1]


DEFAULT = object()


def dis(standings=DEFAULT, disqualified=DEFAULT, team="red", reason="cheating"):
    return disqualify_participant(table() if standings is DEFAULT else standings, [] if disqualified is DEFAULT else disqualified, team, reason)


def rec(standings=DEFAULT, disqualified=DEFAULT):
    return recompute_rankings(table() if standings is DEFAULT else standings, [] if disqualified is DEFAULT else disqualified)


class TestRandom(unittest.TestCase):
    def test_rt_rankings_match_manual_seed_1(self):
        rng = random.Random(1)
        names = ['red', 'blue', 'green', 'gold', 'pink', 'teal', 'navy', 'lime']
        rng.shuffle(names)
        standings = [row(names[i], rng.randint(0, 5), rng.choice([0, 10, 20, 30])) for i in range(rng.randint(0, 8))]
        removed = [dq(n) for n in names[:8] if rng.random() < 0.3]
        result = ok(rec(standings, removed))
        gone = {d['team'] for d in removed}
        kept = [s for s in standings if s['team'] not in gone]
        self.assertEqual(len(result), len(kept))
        keys = [(-r['solved'], r['penalty'], r['team']) for r in result]
        self.assertEqual(keys, sorted(keys))
        for index, entry in enumerate(result):
            better = sum(1 for other in kept if (-other['solved'], other['penalty']) < (-entry['solved'], entry['penalty']))
            self.assertEqual(entry['rank'], better + 1)

    def test_rt_rankings_match_manual_seed_2(self):
        rng = random.Random(2)
        names = ['red', 'blue', 'green', 'gold', 'pink', 'teal', 'navy', 'lime']
        rng.shuffle(names)
        standings = [row(names[i], rng.randint(0, 5), rng.choice([0, 10, 20, 30])) for i in range(rng.randint(0, 8))]
        removed = [dq(n) for n in names[:8] if rng.random() < 0.3]
        result = ok(rec(standings, removed))
        gone = {d['team'] for d in removed}
        kept = [s for s in standings if s['team'] not in gone]
        self.assertEqual(len(result), len(kept))
        keys = [(-r['solved'], r['penalty'], r['team']) for r in result]
        self.assertEqual(keys, sorted(keys))
        for index, entry in enumerate(result):
            better = sum(1 for other in kept if (-other['solved'], other['penalty']) < (-entry['solved'], entry['penalty']))
            self.assertEqual(entry['rank'], better + 1)

    def test_rt_rankings_match_manual_seed_3(self):
        rng = random.Random(3)
        names = ['red', 'blue', 'green', 'gold', 'pink', 'teal', 'navy', 'lime']
        rng.shuffle(names)
        standings = [row(names[i], rng.randint(0, 5), rng.choice([0, 10, 20, 30])) for i in range(rng.randint(0, 8))]
        removed = [dq(n) for n in names[:8] if rng.random() < 0.3]
        result = ok(rec(standings, removed))
        gone = {d['team'] for d in removed}
        kept = [s for s in standings if s['team'] not in gone]
        self.assertEqual(len(result), len(kept))
        keys = [(-r['solved'], r['penalty'], r['team']) for r in result]
        self.assertEqual(keys, sorted(keys))
        for index, entry in enumerate(result):
            better = sum(1 for other in kept if (-other['solved'], other['penalty']) < (-entry['solved'], entry['penalty']))
            self.assertEqual(entry['rank'], better + 1)

    def test_rt_rankings_match_manual_seed_4(self):
        rng = random.Random(4)
        names = ['red', 'blue', 'green', 'gold', 'pink', 'teal', 'navy', 'lime']
        rng.shuffle(names)
        standings = [row(names[i], rng.randint(0, 5), rng.choice([0, 10, 20, 30])) for i in range(rng.randint(0, 8))]
        removed = [dq(n) for n in names[:8] if rng.random() < 0.3]
        result = ok(rec(standings, removed))
        gone = {d['team'] for d in removed}
        kept = [s for s in standings if s['team'] not in gone]
        self.assertEqual(len(result), len(kept))
        keys = [(-r['solved'], r['penalty'], r['team']) for r in result]
        self.assertEqual(keys, sorted(keys))
        for index, entry in enumerate(result):
            better = sum(1 for other in kept if (-other['solved'], other['penalty']) < (-entry['solved'], entry['penalty']))
            self.assertEqual(entry['rank'], better + 1)

    def test_rt_rankings_match_manual_seed_5(self):
        rng = random.Random(5)
        names = ['red', 'blue', 'green', 'gold', 'pink', 'teal', 'navy', 'lime']
        rng.shuffle(names)
        standings = [row(names[i], rng.randint(0, 5), rng.choice([0, 10, 20, 30])) for i in range(rng.randint(0, 8))]
        removed = [dq(n) for n in names[:8] if rng.random() < 0.3]
        result = ok(rec(standings, removed))
        gone = {d['team'] for d in removed}
        kept = [s for s in standings if s['team'] not in gone]
        self.assertEqual(len(result), len(kept))
        keys = [(-r['solved'], r['penalty'], r['team']) for r in result]
        self.assertEqual(keys, sorted(keys))
        for index, entry in enumerate(result):
            better = sum(1 for other in kept if (-other['solved'], other['penalty']) < (-entry['solved'], entry['penalty']))
            self.assertEqual(entry['rank'], better + 1)

    def test_rt_rankings_match_manual_seed_6(self):
        rng = random.Random(6)
        names = ['red', 'blue', 'green', 'gold', 'pink', 'teal', 'navy', 'lime']
        rng.shuffle(names)
        standings = [row(names[i], rng.randint(0, 5), rng.choice([0, 10, 20, 30])) for i in range(rng.randint(0, 8))]
        removed = [dq(n) for n in names[:8] if rng.random() < 0.3]
        result = ok(rec(standings, removed))
        gone = {d['team'] for d in removed}
        kept = [s for s in standings if s['team'] not in gone]
        self.assertEqual(len(result), len(kept))
        keys = [(-r['solved'], r['penalty'], r['team']) for r in result]
        self.assertEqual(keys, sorted(keys))
        for index, entry in enumerate(result):
            better = sum(1 for other in kept if (-other['solved'], other['penalty']) < (-entry['solved'], entry['penalty']))
            self.assertEqual(entry['rank'], better + 1)

    def test_rt_rankings_match_manual_seed_7(self):
        rng = random.Random(7)
        names = ['red', 'blue', 'green', 'gold', 'pink', 'teal', 'navy', 'lime']
        rng.shuffle(names)
        standings = [row(names[i], rng.randint(0, 5), rng.choice([0, 10, 20, 30])) for i in range(rng.randint(0, 8))]
        removed = [dq(n) for n in names[:8] if rng.random() < 0.3]
        result = ok(rec(standings, removed))
        gone = {d['team'] for d in removed}
        kept = [s for s in standings if s['team'] not in gone]
        self.assertEqual(len(result), len(kept))
        keys = [(-r['solved'], r['penalty'], r['team']) for r in result]
        self.assertEqual(keys, sorted(keys))
        for index, entry in enumerate(result):
            better = sum(1 for other in kept if (-other['solved'], other['penalty']) < (-entry['solved'], entry['penalty']))
            self.assertEqual(entry['rank'], better + 1)

    def test_rt_rankings_match_manual_seed_8(self):
        rng = random.Random(8)
        names = ['red', 'blue', 'green', 'gold', 'pink', 'teal', 'navy', 'lime']
        rng.shuffle(names)
        standings = [row(names[i], rng.randint(0, 5), rng.choice([0, 10, 20, 30])) for i in range(rng.randint(0, 8))]
        removed = [dq(n) for n in names[:8] if rng.random() < 0.3]
        result = ok(rec(standings, removed))
        gone = {d['team'] for d in removed}
        kept = [s for s in standings if s['team'] not in gone]
        self.assertEqual(len(result), len(kept))
        keys = [(-r['solved'], r['penalty'], r['team']) for r in result]
        self.assertEqual(keys, sorted(keys))
        for index, entry in enumerate(result):
            better = sum(1 for other in kept if (-other['solved'], other['penalty']) < (-entry['solved'], entry['penalty']))
            self.assertEqual(entry['rank'], better + 1)

    def test_rt_rankings_match_manual_seed_9(self):
        rng = random.Random(9)
        names = ['red', 'blue', 'green', 'gold', 'pink', 'teal', 'navy', 'lime']
        rng.shuffle(names)
        standings = [row(names[i], rng.randint(0, 5), rng.choice([0, 10, 20, 30])) for i in range(rng.randint(0, 8))]
        removed = [dq(n) for n in names[:8] if rng.random() < 0.3]
        result = ok(rec(standings, removed))
        gone = {d['team'] for d in removed}
        kept = [s for s in standings if s['team'] not in gone]
        self.assertEqual(len(result), len(kept))
        keys = [(-r['solved'], r['penalty'], r['team']) for r in result]
        self.assertEqual(keys, sorted(keys))
        for index, entry in enumerate(result):
            better = sum(1 for other in kept if (-other['solved'], other['penalty']) < (-entry['solved'], entry['penalty']))
            self.assertEqual(entry['rank'], better + 1)

    def test_rt_rankings_match_manual_seed_10(self):
        rng = random.Random(10)
        names = ['red', 'blue', 'green', 'gold', 'pink', 'teal', 'navy', 'lime']
        rng.shuffle(names)
        standings = [row(names[i], rng.randint(0, 5), rng.choice([0, 10, 20, 30])) for i in range(rng.randint(0, 8))]
        removed = [dq(n) for n in names[:8] if rng.random() < 0.3]
        result = ok(rec(standings, removed))
        gone = {d['team'] for d in removed}
        kept = [s for s in standings if s['team'] not in gone]
        self.assertEqual(len(result), len(kept))
        keys = [(-r['solved'], r['penalty'], r['team']) for r in result]
        self.assertEqual(keys, sorted(keys))
        for index, entry in enumerate(result):
            better = sum(1 for other in kept if (-other['solved'], other['penalty']) < (-entry['solved'], entry['penalty']))
            self.assertEqual(entry['rank'], better + 1)

    def test_rt_rankings_match_manual_seed_11(self):
        rng = random.Random(11)
        names = ['red', 'blue', 'green', 'gold', 'pink', 'teal', 'navy', 'lime']
        rng.shuffle(names)
        standings = [row(names[i], rng.randint(0, 5), rng.choice([0, 10, 20, 30])) for i in range(rng.randint(0, 8))]
        removed = [dq(n) for n in names[:8] if rng.random() < 0.3]
        result = ok(rec(standings, removed))
        gone = {d['team'] for d in removed}
        kept = [s for s in standings if s['team'] not in gone]
        self.assertEqual(len(result), len(kept))
        keys = [(-r['solved'], r['penalty'], r['team']) for r in result]
        self.assertEqual(keys, sorted(keys))
        for index, entry in enumerate(result):
            better = sum(1 for other in kept if (-other['solved'], other['penalty']) < (-entry['solved'], entry['penalty']))
            self.assertEqual(entry['rank'], better + 1)

    def test_rt_rankings_match_manual_seed_12(self):
        rng = random.Random(12)
        names = ['red', 'blue', 'green', 'gold', 'pink', 'teal', 'navy', 'lime']
        rng.shuffle(names)
        standings = [row(names[i], rng.randint(0, 5), rng.choice([0, 10, 20, 30])) for i in range(rng.randint(0, 8))]
        removed = [dq(n) for n in names[:8] if rng.random() < 0.3]
        result = ok(rec(standings, removed))
        gone = {d['team'] for d in removed}
        kept = [s for s in standings if s['team'] not in gone]
        self.assertEqual(len(result), len(kept))
        keys = [(-r['solved'], r['penalty'], r['team']) for r in result]
        self.assertEqual(keys, sorted(keys))
        for index, entry in enumerate(result):
            better = sum(1 for other in kept if (-other['solved'], other['penalty']) < (-entry['solved'], entry['penalty']))
            self.assertEqual(entry['rank'], better + 1)

    def test_rt_disqualify_sequence_seed_1(self):
        rng = random.Random(1)
        names = ['t%d' % i for i in range(rng.randint(2, 9))]
        standings = [row(n, rng.randint(0, 4), rng.randint(0, 50)) for n in names]
        removed = []
        order = names[:]
        rng.shuffle(order)
        for index, name in enumerate(order[:-1]):
            result = ok(disqualify_participant(standings, removed, name, 'reason %d' % index))
            removed = result['disqualified']
            self.assertEqual(len(removed), index + 1)
            self.assertEqual(len(result['rankings']), len(names) - index - 1)
            self.assertNotIn(name, [r['team'] for r in result['rankings']])
            self.assertEqual(disqualify_participant(standings, removed, name, 'again'), (False, 'Already disqualified'))

    def test_rt_disqualify_sequence_seed_2(self):
        rng = random.Random(2)
        names = ['t%d' % i for i in range(rng.randint(2, 9))]
        standings = [row(n, rng.randint(0, 4), rng.randint(0, 50)) for n in names]
        removed = []
        order = names[:]
        rng.shuffle(order)
        for index, name in enumerate(order[:-1]):
            result = ok(disqualify_participant(standings, removed, name, 'reason %d' % index))
            removed = result['disqualified']
            self.assertEqual(len(removed), index + 1)
            self.assertEqual(len(result['rankings']), len(names) - index - 1)
            self.assertNotIn(name, [r['team'] for r in result['rankings']])
            self.assertEqual(disqualify_participant(standings, removed, name, 'again'), (False, 'Already disqualified'))

    def test_rt_disqualify_sequence_seed_3(self):
        rng = random.Random(3)
        names = ['t%d' % i for i in range(rng.randint(2, 9))]
        standings = [row(n, rng.randint(0, 4), rng.randint(0, 50)) for n in names]
        removed = []
        order = names[:]
        rng.shuffle(order)
        for index, name in enumerate(order[:-1]):
            result = ok(disqualify_participant(standings, removed, name, 'reason %d' % index))
            removed = result['disqualified']
            self.assertEqual(len(removed), index + 1)
            self.assertEqual(len(result['rankings']), len(names) - index - 1)
            self.assertNotIn(name, [r['team'] for r in result['rankings']])
            self.assertEqual(disqualify_participant(standings, removed, name, 'again'), (False, 'Already disqualified'))

    def test_rt_disqualify_sequence_seed_4(self):
        rng = random.Random(4)
        names = ['t%d' % i for i in range(rng.randint(2, 9))]
        standings = [row(n, rng.randint(0, 4), rng.randint(0, 50)) for n in names]
        removed = []
        order = names[:]
        rng.shuffle(order)
        for index, name in enumerate(order[:-1]):
            result = ok(disqualify_participant(standings, removed, name, 'reason %d' % index))
            removed = result['disqualified']
            self.assertEqual(len(removed), index + 1)
            self.assertEqual(len(result['rankings']), len(names) - index - 1)
            self.assertNotIn(name, [r['team'] for r in result['rankings']])
            self.assertEqual(disqualify_participant(standings, removed, name, 'again'), (False, 'Already disqualified'))

    def test_rt_disqualify_sequence_seed_5(self):
        rng = random.Random(5)
        names = ['t%d' % i for i in range(rng.randint(2, 9))]
        standings = [row(n, rng.randint(0, 4), rng.randint(0, 50)) for n in names]
        removed = []
        order = names[:]
        rng.shuffle(order)
        for index, name in enumerate(order[:-1]):
            result = ok(disqualify_participant(standings, removed, name, 'reason %d' % index))
            removed = result['disqualified']
            self.assertEqual(len(removed), index + 1)
            self.assertEqual(len(result['rankings']), len(names) - index - 1)
            self.assertNotIn(name, [r['team'] for r in result['rankings']])
            self.assertEqual(disqualify_participant(standings, removed, name, 'again'), (False, 'Already disqualified'))

    def test_rt_disqualify_sequence_seed_6(self):
        rng = random.Random(6)
        names = ['t%d' % i for i in range(rng.randint(2, 9))]
        standings = [row(n, rng.randint(0, 4), rng.randint(0, 50)) for n in names]
        removed = []
        order = names[:]
        rng.shuffle(order)
        for index, name in enumerate(order[:-1]):
            result = ok(disqualify_participant(standings, removed, name, 'reason %d' % index))
            removed = result['disqualified']
            self.assertEqual(len(removed), index + 1)
            self.assertEqual(len(result['rankings']), len(names) - index - 1)
            self.assertNotIn(name, [r['team'] for r in result['rankings']])
            self.assertEqual(disqualify_participant(standings, removed, name, 'again'), (False, 'Already disqualified'))

    def test_rt_bad_values_seed_1(self):
        rng = random.Random(1)
        junk = [None, 5, 1.5, True, [], {}, '', '   ', ('a',)]
        for _ in range(20):
            bad = rng.choice(junk)
            self.assertFalse(dis(team=bad)[0])
            self.assertFalse(dis(reason=bad)[0])
            self.assertFalse(rec([row(team=bad)])[0])

    def test_rt_bad_values_seed_2(self):
        rng = random.Random(2)
        junk = [None, 5, 1.5, True, [], {}, '', '   ', ('a',)]
        for _ in range(20):
            bad = rng.choice(junk)
            self.assertFalse(dis(team=bad)[0])
            self.assertFalse(dis(reason=bad)[0])
            self.assertFalse(rec([row(team=bad)])[0])

    def test_rt_bad_values_seed_3(self):
        rng = random.Random(3)
        junk = [None, 5, 1.5, True, [], {}, '', '   ', ('a',)]
        for _ in range(20):
            bad = rng.choice(junk)
            self.assertFalse(dis(team=bad)[0])
            self.assertFalse(dis(reason=bad)[0])
            self.assertFalse(rec([row(team=bad)])[0])

    def test_rt_bad_values_seed_4(self):
        rng = random.Random(4)
        junk = [None, 5, 1.5, True, [], {}, '', '   ', ('a',)]
        for _ in range(20):
            bad = rng.choice(junk)
            self.assertFalse(dis(team=bad)[0])
            self.assertFalse(dis(reason=bad)[0])
            self.assertFalse(rec([row(team=bad)])[0])

    def test_rt_bad_values_seed_5(self):
        rng = random.Random(5)
        junk = [None, 5, 1.5, True, [], {}, '', '   ', ('a',)]
        for _ in range(20):
            bad = rng.choice(junk)
            self.assertFalse(dis(team=bad)[0])
            self.assertFalse(dis(reason=bad)[0])
            self.assertFalse(rec([row(team=bad)])[0])

    def test_rt_bad_values_seed_6(self):
        rng = random.Random(6)
        junk = [None, 5, 1.5, True, [], {}, '', '   ', ('a',)]
        for _ in range(20):
            bad = rng.choice(junk)
            self.assertFalse(dis(team=bad)[0])
            self.assertFalse(dis(reason=bad)[0])
            self.assertFalse(rec([row(team=bad)])[0])

    def test_rt_bad_rows_seed_1(self):
        rng = random.Random(1)
        for _ in range(20):
            choice = rng.randint(0, 4)
            if choice == 0:
                data = [rng.choice([None, 'x', 5, [], ()])]
            elif choice == 1:
                data = [row(solved=rng.choice([-1, 1.5, True, 'a', None]))]
            elif choice == 2:
                data = [row(penalty=rng.choice([-1, True, 'a', None]))]
            elif choice == 3:
                data = [row(team=rng.choice([None, '', ' ', 7]))]
            else:
                data = [row('a'), row(rng.choice(['a', 'A', ' a']))]
            self.assertFalse(rec(data)[0])

    def test_rt_bad_rows_seed_2(self):
        rng = random.Random(2)
        for _ in range(20):
            choice = rng.randint(0, 4)
            if choice == 0:
                data = [rng.choice([None, 'x', 5, [], ()])]
            elif choice == 1:
                data = [row(solved=rng.choice([-1, 1.5, True, 'a', None]))]
            elif choice == 2:
                data = [row(penalty=rng.choice([-1, True, 'a', None]))]
            elif choice == 3:
                data = [row(team=rng.choice([None, '', ' ', 7]))]
            else:
                data = [row('a'), row(rng.choice(['a', 'A', ' a']))]
            self.assertFalse(rec(data)[0])

    def test_rt_bad_rows_seed_3(self):
        rng = random.Random(3)
        for _ in range(20):
            choice = rng.randint(0, 4)
            if choice == 0:
                data = [rng.choice([None, 'x', 5, [], ()])]
            elif choice == 1:
                data = [row(solved=rng.choice([-1, 1.5, True, 'a', None]))]
            elif choice == 2:
                data = [row(penalty=rng.choice([-1, True, 'a', None]))]
            elif choice == 3:
                data = [row(team=rng.choice([None, '', ' ', 7]))]
            else:
                data = [row('a'), row(rng.choice(['a', 'A', ' a']))]
            self.assertFalse(rec(data)[0])

    def test_rt_bad_rows_seed_4(self):
        rng = random.Random(4)
        for _ in range(20):
            choice = rng.randint(0, 4)
            if choice == 0:
                data = [rng.choice([None, 'x', 5, [], ()])]
            elif choice == 1:
                data = [row(solved=rng.choice([-1, 1.5, True, 'a', None]))]
            elif choice == 2:
                data = [row(penalty=rng.choice([-1, True, 'a', None]))]
            elif choice == 3:
                data = [row(team=rng.choice([None, '', ' ', 7]))]
            else:
                data = [row('a'), row(rng.choice(['a', 'A', ' a']))]
            self.assertFalse(rec(data)[0])

    def test_rt_bad_rows_seed_5(self):
        rng = random.Random(5)
        for _ in range(20):
            choice = rng.randint(0, 4)
            if choice == 0:
                data = [rng.choice([None, 'x', 5, [], ()])]
            elif choice == 1:
                data = [row(solved=rng.choice([-1, 1.5, True, 'a', None]))]
            elif choice == 2:
                data = [row(penalty=rng.choice([-1, True, 'a', None]))]
            elif choice == 3:
                data = [row(team=rng.choice([None, '', ' ', 7]))]
            else:
                data = [row('a'), row(rng.choice(['a', 'A', ' a']))]
            self.assertFalse(rec(data)[0])

    def test_rt_bad_rows_seed_6(self):
        rng = random.Random(6)
        for _ in range(20):
            choice = rng.randint(0, 4)
            if choice == 0:
                data = [rng.choice([None, 'x', 5, [], ()])]
            elif choice == 1:
                data = [row(solved=rng.choice([-1, 1.5, True, 'a', None]))]
            elif choice == 2:
                data = [row(penalty=rng.choice([-1, True, 'a', None]))]
            elif choice == 3:
                data = [row(team=rng.choice([None, '', ' ', 7]))]
            else:
                data = [row('a'), row(rng.choice(['a', 'A', ' a']))]
            self.assertFalse(rec(data)[0])

    def test_rt_random_error_messages(self):
        rng = random.Random(31)
        for _ in range(30):
            choice = rng.randint(0, 6)
            if choice == 0:
                self.assertEqual(dis(standings=rng.choice([None, 'x', (), 5])), (False, 'Invalid standings'))
            elif choice == 1:
                self.assertEqual(dis(disqualified=rng.choice([None, 'x', (), [5], [{}]])), (False, 'Invalid disqualified list'))
            elif choice == 2:
                self.assertEqual(rec(disqualified=rng.choice([None, 'x', (), [5], [dq('a', '')]])), (False, 'Invalid disqualified list'))
            elif choice == 3:
                self.assertEqual(dis(team=rng.choice(['nobody', 'x', 'redd'])), (False, 'Team not found'))
            elif choice == 4:
                self.assertEqual(rec([row('a', 1, 1), row(rng.choice(['a', 'A', ' a ']), 2, 2)]), (False, 'Duplicate team'))
            elif choice == 5:
                self.assertEqual(rec([row(solved=rng.choice([True, False]))]), (False, 'Invalid standings'))
            else:
                self.assertEqual(dis(disqualified=[dq('red')], team=rng.choice(['red', 'RED', ' red '])), (False, 'Already disqualified'))

    def test_rt_reason_lengths(self):
        rng = random.Random(77)
        for _ in range(40):
            length = rng.randint(1, 300)
            self.assertEqual(dis(reason='x' * length)[0], length <= 200)

    def test_rt_inputs_not_changed(self):
        rng = random.Random(78)
        standings = [row('t%d' % i, rng.randint(0, 4), rng.randint(0, 30)) for i in range(6)]
        removed = [dq('t0')]
        before = ([dict(s) for s in standings], [dict(d) for d in removed])
        dis(standings, removed, 't3', 'x')
        rec(standings, removed)
        self.assertEqual((standings, removed), before)

