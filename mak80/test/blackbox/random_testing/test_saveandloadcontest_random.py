# Black-box testing, technique: random testing
# Tool: unittest (coverage.py for coverage). Function under test: save_contest_state, load_contest_state in saveandloadcontest.py
# Each test states its input and expected result; run to see the actual result.

import json
import os
import random
import tempfile
import unittest
from mak80.saveandloadcontest import save_contest_state, load_contest_state, _check_state, _is_text, REQUIRED_KEYS


def good(name="Spring Cup", teams=("red", "blue"), problems=("A", "B"), submissions=({"team": "red", "problem": "A", "minute": 5},)):
    return {"name": name, "teams": list(teams), "problems": list(problems), "submissions": [dict(s) for s in submissions]}


def ok(result):
    assert result[0] is True, result
    return result[1]


class TestRandom(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.path = os.path.join(self.folder.name, "state.json")

    def tearDown(self):
        self.folder.cleanup()

    def write_raw(self, text, name="state.json"):
        path = os.path.join(self.folder.name, name)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)
        return path

    def test_rt_roundtrip_seed_1(self):
        rng = random.Random(1)
        state = good(
            name='cup%d' % rng.randint(1, 99),
            teams=['team%d' % i for i in range(rng.randint(0, 8))],
            problems=[chr(65 + i) for i in range(rng.randint(0, 6))],
            submissions=[{'team': 'team%d' % rng.randint(0, 7), 'problem': chr(65 + rng.randint(0, 5)), 'minute': rng.randint(0, 300), 'ok': rng.choice([True, False])} for _ in range(rng.randint(0, 25))],
        )
        self.assertTrue(save_contest_state(state, self.path)[0])
        self.assertEqual(load_contest_state(self.path), (True, state))

    def test_rt_roundtrip_seed_2(self):
        rng = random.Random(2)
        state = good(
            name='cup%d' % rng.randint(1, 99),
            teams=['team%d' % i for i in range(rng.randint(0, 8))],
            problems=[chr(65 + i) for i in range(rng.randint(0, 6))],
            submissions=[{'team': 'team%d' % rng.randint(0, 7), 'problem': chr(65 + rng.randint(0, 5)), 'minute': rng.randint(0, 300), 'ok': rng.choice([True, False])} for _ in range(rng.randint(0, 25))],
        )
        self.assertTrue(save_contest_state(state, self.path)[0])
        self.assertEqual(load_contest_state(self.path), (True, state))

    def test_rt_roundtrip_seed_3(self):
        rng = random.Random(3)
        state = good(
            name='cup%d' % rng.randint(1, 99),
            teams=['team%d' % i for i in range(rng.randint(0, 8))],
            problems=[chr(65 + i) for i in range(rng.randint(0, 6))],
            submissions=[{'team': 'team%d' % rng.randint(0, 7), 'problem': chr(65 + rng.randint(0, 5)), 'minute': rng.randint(0, 300), 'ok': rng.choice([True, False])} for _ in range(rng.randint(0, 25))],
        )
        self.assertTrue(save_contest_state(state, self.path)[0])
        self.assertEqual(load_contest_state(self.path), (True, state))

    def test_rt_roundtrip_seed_4(self):
        rng = random.Random(4)
        state = good(
            name='cup%d' % rng.randint(1, 99),
            teams=['team%d' % i for i in range(rng.randint(0, 8))],
            problems=[chr(65 + i) for i in range(rng.randint(0, 6))],
            submissions=[{'team': 'team%d' % rng.randint(0, 7), 'problem': chr(65 + rng.randint(0, 5)), 'minute': rng.randint(0, 300), 'ok': rng.choice([True, False])} for _ in range(rng.randint(0, 25))],
        )
        self.assertTrue(save_contest_state(state, self.path)[0])
        self.assertEqual(load_contest_state(self.path), (True, state))

    def test_rt_roundtrip_seed_5(self):
        rng = random.Random(5)
        state = good(
            name='cup%d' % rng.randint(1, 99),
            teams=['team%d' % i for i in range(rng.randint(0, 8))],
            problems=[chr(65 + i) for i in range(rng.randint(0, 6))],
            submissions=[{'team': 'team%d' % rng.randint(0, 7), 'problem': chr(65 + rng.randint(0, 5)), 'minute': rng.randint(0, 300), 'ok': rng.choice([True, False])} for _ in range(rng.randint(0, 25))],
        )
        self.assertTrue(save_contest_state(state, self.path)[0])
        self.assertEqual(load_contest_state(self.path), (True, state))

    def test_rt_roundtrip_seed_6(self):
        rng = random.Random(6)
        state = good(
            name='cup%d' % rng.randint(1, 99),
            teams=['team%d' % i for i in range(rng.randint(0, 8))],
            problems=[chr(65 + i) for i in range(rng.randint(0, 6))],
            submissions=[{'team': 'team%d' % rng.randint(0, 7), 'problem': chr(65 + rng.randint(0, 5)), 'minute': rng.randint(0, 300), 'ok': rng.choice([True, False])} for _ in range(rng.randint(0, 25))],
        )
        self.assertTrue(save_contest_state(state, self.path)[0])
        self.assertEqual(load_contest_state(self.path), (True, state))

    def test_rt_roundtrip_seed_7(self):
        rng = random.Random(7)
        state = good(
            name='cup%d' % rng.randint(1, 99),
            teams=['team%d' % i for i in range(rng.randint(0, 8))],
            problems=[chr(65 + i) for i in range(rng.randint(0, 6))],
            submissions=[{'team': 'team%d' % rng.randint(0, 7), 'problem': chr(65 + rng.randint(0, 5)), 'minute': rng.randint(0, 300), 'ok': rng.choice([True, False])} for _ in range(rng.randint(0, 25))],
        )
        self.assertTrue(save_contest_state(state, self.path)[0])
        self.assertEqual(load_contest_state(self.path), (True, state))

    def test_rt_roundtrip_seed_8(self):
        rng = random.Random(8)
        state = good(
            name='cup%d' % rng.randint(1, 99),
            teams=['team%d' % i for i in range(rng.randint(0, 8))],
            problems=[chr(65 + i) for i in range(rng.randint(0, 6))],
            submissions=[{'team': 'team%d' % rng.randint(0, 7), 'problem': chr(65 + rng.randint(0, 5)), 'minute': rng.randint(0, 300), 'ok': rng.choice([True, False])} for _ in range(rng.randint(0, 25))],
        )
        self.assertTrue(save_contest_state(state, self.path)[0])
        self.assertEqual(load_contest_state(self.path), (True, state))

    def test_rt_roundtrip_seed_9(self):
        rng = random.Random(9)
        state = good(
            name='cup%d' % rng.randint(1, 99),
            teams=['team%d' % i for i in range(rng.randint(0, 8))],
            problems=[chr(65 + i) for i in range(rng.randint(0, 6))],
            submissions=[{'team': 'team%d' % rng.randint(0, 7), 'problem': chr(65 + rng.randint(0, 5)), 'minute': rng.randint(0, 300), 'ok': rng.choice([True, False])} for _ in range(rng.randint(0, 25))],
        )
        self.assertTrue(save_contest_state(state, self.path)[0])
        self.assertEqual(load_contest_state(self.path), (True, state))

    def test_rt_roundtrip_seed_10(self):
        rng = random.Random(10)
        state = good(
            name='cup%d' % rng.randint(1, 99),
            teams=['team%d' % i for i in range(rng.randint(0, 8))],
            problems=[chr(65 + i) for i in range(rng.randint(0, 6))],
            submissions=[{'team': 'team%d' % rng.randint(0, 7), 'problem': chr(65 + rng.randint(0, 5)), 'minute': rng.randint(0, 300), 'ok': rng.choice([True, False])} for _ in range(rng.randint(0, 25))],
        )
        self.assertTrue(save_contest_state(state, self.path)[0])
        self.assertEqual(load_contest_state(self.path), (True, state))

    def test_rt_roundtrip_seed_11(self):
        rng = random.Random(11)
        state = good(
            name='cup%d' % rng.randint(1, 99),
            teams=['team%d' % i for i in range(rng.randint(0, 8))],
            problems=[chr(65 + i) for i in range(rng.randint(0, 6))],
            submissions=[{'team': 'team%d' % rng.randint(0, 7), 'problem': chr(65 + rng.randint(0, 5)), 'minute': rng.randint(0, 300), 'ok': rng.choice([True, False])} for _ in range(rng.randint(0, 25))],
        )
        self.assertTrue(save_contest_state(state, self.path)[0])
        self.assertEqual(load_contest_state(self.path), (True, state))

    def test_rt_roundtrip_seed_12(self):
        rng = random.Random(12)
        state = good(
            name='cup%d' % rng.randint(1, 99),
            teams=['team%d' % i for i in range(rng.randint(0, 8))],
            problems=[chr(65 + i) for i in range(rng.randint(0, 6))],
            submissions=[{'team': 'team%d' % rng.randint(0, 7), 'problem': chr(65 + rng.randint(0, 5)), 'minute': rng.randint(0, 300), 'ok': rng.choice([True, False])} for _ in range(rng.randint(0, 25))],
        )
        self.assertTrue(save_contest_state(state, self.path)[0])
        self.assertEqual(load_contest_state(self.path), (True, state))

    def test_rt_bad_types_rejected_seed_1(self):
        rng = random.Random(1)
        junk = [None, 5, 1.5, True, {}, '', '   ', ('a',)]
        for _ in range(20):
            state = good()
            key = rng.choice(['name', 'teams', 'problems'])
            state[key] = rng.choice(junk)
            self.assertEqual(save_contest_state(state, self.path), (False, 'Invalid state'))

    def test_rt_bad_types_rejected_seed_2(self):
        rng = random.Random(2)
        junk = [None, 5, 1.5, True, {}, '', '   ', ('a',)]
        for _ in range(20):
            state = good()
            key = rng.choice(['name', 'teams', 'problems'])
            state[key] = rng.choice(junk)
            self.assertEqual(save_contest_state(state, self.path), (False, 'Invalid state'))

    def test_rt_bad_types_rejected_seed_3(self):
        rng = random.Random(3)
        junk = [None, 5, 1.5, True, {}, '', '   ', ('a',)]
        for _ in range(20):
            state = good()
            key = rng.choice(['name', 'teams', 'problems'])
            state[key] = rng.choice(junk)
            self.assertEqual(save_contest_state(state, self.path), (False, 'Invalid state'))

    def test_rt_bad_types_rejected_seed_4(self):
        rng = random.Random(4)
        junk = [None, 5, 1.5, True, {}, '', '   ', ('a',)]
        for _ in range(20):
            state = good()
            key = rng.choice(['name', 'teams', 'problems'])
            state[key] = rng.choice(junk)
            self.assertEqual(save_contest_state(state, self.path), (False, 'Invalid state'))

    def test_rt_bad_types_rejected_seed_5(self):
        rng = random.Random(5)
        junk = [None, 5, 1.5, True, {}, '', '   ', ('a',)]
        for _ in range(20):
            state = good()
            key = rng.choice(['name', 'teams', 'problems'])
            state[key] = rng.choice(junk)
            self.assertEqual(save_contest_state(state, self.path), (False, 'Invalid state'))

    def test_rt_bad_types_rejected_seed_6(self):
        rng = random.Random(6)
        junk = [None, 5, 1.5, True, {}, '', '   ', ('a',)]
        for _ in range(20):
            state = good()
            key = rng.choice(['name', 'teams', 'problems'])
            state[key] = rng.choice(junk)
            self.assertEqual(save_contest_state(state, self.path), (False, 'Invalid state'))

    def test_rt_bad_paths_seed_1(self):
        rng = random.Random(1)
        junk = [None, 5, '', '  ', 'a.txt', 'state', 'x.jsonn', [], {}]
        for _ in range(20):
            bad = rng.choice(junk)
            self.assertEqual(save_contest_state(good(), bad), (False, 'Invalid path'))
            self.assertEqual(load_contest_state(bad), (False, 'Invalid path'))

    def test_rt_bad_paths_seed_2(self):
        rng = random.Random(2)
        junk = [None, 5, '', '  ', 'a.txt', 'state', 'x.jsonn', [], {}]
        for _ in range(20):
            bad = rng.choice(junk)
            self.assertEqual(save_contest_state(good(), bad), (False, 'Invalid path'))
            self.assertEqual(load_contest_state(bad), (False, 'Invalid path'))

    def test_rt_bad_paths_seed_3(self):
        rng = random.Random(3)
        junk = [None, 5, '', '  ', 'a.txt', 'state', 'x.jsonn', [], {}]
        for _ in range(20):
            bad = rng.choice(junk)
            self.assertEqual(save_contest_state(good(), bad), (False, 'Invalid path'))
            self.assertEqual(load_contest_state(bad), (False, 'Invalid path'))

    def test_rt_bad_paths_seed_4(self):
        rng = random.Random(4)
        junk = [None, 5, '', '  ', 'a.txt', 'state', 'x.jsonn', [], {}]
        for _ in range(20):
            bad = rng.choice(junk)
            self.assertEqual(save_contest_state(good(), bad), (False, 'Invalid path'))
            self.assertEqual(load_contest_state(bad), (False, 'Invalid path'))

    def test_rt_bad_paths_seed_5(self):
        rng = random.Random(5)
        junk = [None, 5, '', '  ', 'a.txt', 'state', 'x.jsonn', [], {}]
        for _ in range(20):
            bad = rng.choice(junk)
            self.assertEqual(save_contest_state(good(), bad), (False, 'Invalid path'))
            self.assertEqual(load_contest_state(bad), (False, 'Invalid path'))

    def test_rt_bad_paths_seed_6(self):
        rng = random.Random(6)
        junk = [None, 5, '', '  ', 'a.txt', 'state', 'x.jsonn', [], {}]
        for _ in range(20):
            bad = rng.choice(junk)
            self.assertEqual(save_contest_state(good(), bad), (False, 'Invalid path'))
            self.assertEqual(load_contest_state(bad), (False, 'Invalid path'))

    def test_rt_random_text_files_seed_1(self):
        rng = random.Random(1)
        alphabet = '{}[]:,"abc 12'
        for index in range(15):
            text = ''.join(rng.choice(alphabet) for _ in range(rng.randint(0, 12)))
            path = self.write_raw(text, 'r%d.json' % index)
            result = load_contest_state(path)
            self.assertFalse(result[0])
            self.assertIn(result[1], ('Invalid JSON', 'Invalid state'))

    def test_rt_random_text_files_seed_2(self):
        rng = random.Random(2)
        alphabet = '{}[]:,"abc 12'
        for index in range(15):
            text = ''.join(rng.choice(alphabet) for _ in range(rng.randint(0, 12)))
            path = self.write_raw(text, 'r%d.json' % index)
            result = load_contest_state(path)
            self.assertFalse(result[0])
            self.assertIn(result[1], ('Invalid JSON', 'Invalid state'))

    def test_rt_random_text_files_seed_3(self):
        rng = random.Random(3)
        alphabet = '{}[]:,"abc 12'
        for index in range(15):
            text = ''.join(rng.choice(alphabet) for _ in range(rng.randint(0, 12)))
            path = self.write_raw(text, 'r%d.json' % index)
            result = load_contest_state(path)
            self.assertFalse(result[0])
            self.assertIn(result[1], ('Invalid JSON', 'Invalid state'))

    def test_rt_random_text_files_seed_4(self):
        rng = random.Random(4)
        alphabet = '{}[]:,"abc 12'
        for index in range(15):
            text = ''.join(rng.choice(alphabet) for _ in range(rng.randint(0, 12)))
            path = self.write_raw(text, 'r%d.json' % index)
            result = load_contest_state(path)
            self.assertFalse(result[0])
            self.assertIn(result[1], ('Invalid JSON', 'Invalid state'))

    def test_rt_random_text_files_seed_5(self):
        rng = random.Random(5)
        alphabet = '{}[]:,"abc 12'
        for index in range(15):
            text = ''.join(rng.choice(alphabet) for _ in range(rng.randint(0, 12)))
            path = self.write_raw(text, 'r%d.json' % index)
            result = load_contest_state(path)
            self.assertFalse(result[0])
            self.assertIn(result[1], ('Invalid JSON', 'Invalid state'))

    def test_rt_random_text_files_seed_6(self):
        rng = random.Random(6)
        alphabet = '{}[]:,"abc 12'
        for index in range(15):
            text = ''.join(rng.choice(alphabet) for _ in range(rng.randint(0, 12)))
            path = self.write_raw(text, 'r%d.json' % index)
            result = load_contest_state(path)
            self.assertFalse(result[0])
            self.assertIn(result[1], ('Invalid JSON', 'Invalid state'))

    def test_rt_bad_shapes_seed_1(self):
        rng = random.Random(1)
        for _ in range(20):
            state = good()
            choice = rng.randint(0, 5)
            if choice == 0:
                state = rng.choice([None, 'x', 5, [], ()])
            elif choice == 1:
                del state[rng.choice(['name', 'teams', 'problems', 'submissions'])]
            elif choice == 2:
                state['teams'] = ['a', rng.choice([None, 5, '', ' '])]
            elif choice == 3:
                state['problems'] = ['a', rng.choice([None, 5, '', ' '])]
            elif choice == 4:
                state['submissions'] = [{}, rng.choice([None, 5, 'x', []])]
            else:
                state['name'] = rng.choice([None, 5, '', ' '])
            self.assertEqual(save_contest_state(state, self.path), (False, 'Invalid state'))

    def test_rt_bad_shapes_seed_2(self):
        rng = random.Random(2)
        for _ in range(20):
            state = good()
            choice = rng.randint(0, 5)
            if choice == 0:
                state = rng.choice([None, 'x', 5, [], ()])
            elif choice == 1:
                del state[rng.choice(['name', 'teams', 'problems', 'submissions'])]
            elif choice == 2:
                state['teams'] = ['a', rng.choice([None, 5, '', ' '])]
            elif choice == 3:
                state['problems'] = ['a', rng.choice([None, 5, '', ' '])]
            elif choice == 4:
                state['submissions'] = [{}, rng.choice([None, 5, 'x', []])]
            else:
                state['name'] = rng.choice([None, 5, '', ' '])
            self.assertEqual(save_contest_state(state, self.path), (False, 'Invalid state'))

    def test_rt_bad_shapes_seed_3(self):
        rng = random.Random(3)
        for _ in range(20):
            state = good()
            choice = rng.randint(0, 5)
            if choice == 0:
                state = rng.choice([None, 'x', 5, [], ()])
            elif choice == 1:
                del state[rng.choice(['name', 'teams', 'problems', 'submissions'])]
            elif choice == 2:
                state['teams'] = ['a', rng.choice([None, 5, '', ' '])]
            elif choice == 3:
                state['problems'] = ['a', rng.choice([None, 5, '', ' '])]
            elif choice == 4:
                state['submissions'] = [{}, rng.choice([None, 5, 'x', []])]
            else:
                state['name'] = rng.choice([None, 5, '', ' '])
            self.assertEqual(save_contest_state(state, self.path), (False, 'Invalid state'))

    def test_rt_bad_shapes_seed_4(self):
        rng = random.Random(4)
        for _ in range(20):
            state = good()
            choice = rng.randint(0, 5)
            if choice == 0:
                state = rng.choice([None, 'x', 5, [], ()])
            elif choice == 1:
                del state[rng.choice(['name', 'teams', 'problems', 'submissions'])]
            elif choice == 2:
                state['teams'] = ['a', rng.choice([None, 5, '', ' '])]
            elif choice == 3:
                state['problems'] = ['a', rng.choice([None, 5, '', ' '])]
            elif choice == 4:
                state['submissions'] = [{}, rng.choice([None, 5, 'x', []])]
            else:
                state['name'] = rng.choice([None, 5, '', ' '])
            self.assertEqual(save_contest_state(state, self.path), (False, 'Invalid state'))

    def test_rt_bad_shapes_seed_5(self):
        rng = random.Random(5)
        for _ in range(20):
            state = good()
            choice = rng.randint(0, 5)
            if choice == 0:
                state = rng.choice([None, 'x', 5, [], ()])
            elif choice == 1:
                del state[rng.choice(['name', 'teams', 'problems', 'submissions'])]
            elif choice == 2:
                state['teams'] = ['a', rng.choice([None, 5, '', ' '])]
            elif choice == 3:
                state['problems'] = ['a', rng.choice([None, 5, '', ' '])]
            elif choice == 4:
                state['submissions'] = [{}, rng.choice([None, 5, 'x', []])]
            else:
                state['name'] = rng.choice([None, 5, '', ' '])
            self.assertEqual(save_contest_state(state, self.path), (False, 'Invalid state'))

    def test_rt_bad_shapes_seed_6(self):
        rng = random.Random(6)
        for _ in range(20):
            state = good()
            choice = rng.randint(0, 5)
            if choice == 0:
                state = rng.choice([None, 'x', 5, [], ()])
            elif choice == 1:
                del state[rng.choice(['name', 'teams', 'problems', 'submissions'])]
            elif choice == 2:
                state['teams'] = ['a', rng.choice([None, 5, '', ' '])]
            elif choice == 3:
                state['problems'] = ['a', rng.choice([None, 5, '', ' '])]
            elif choice == 4:
                state['submissions'] = [{}, rng.choice([None, 5, 'x', []])]
            else:
                state['name'] = rng.choice([None, 5, '', ' '])
            self.assertEqual(save_contest_state(state, self.path), (False, 'Invalid state'))

    def test_rt_random_missing_and_unreadable_files(self):
        rng = random.Random(21)
        for index in range(10):
            self.assertEqual(load_contest_state(os.path.join(self.folder.name, 'missing%d.json' % index)), (False, 'File not found'))
        folder = os.path.join(self.folder.name, 'dir.json')
        os.mkdir(folder)
        self.assertEqual(load_contest_state(folder), (False, 'Cannot read file'))
        self.assertEqual(save_contest_state(good(), os.path.join(self.folder.name, 'no', 'x.json')), (False, 'Cannot write file'))
        state = good(submissions=[{'k': {rng.randint(1, 9)}}])
        self.assertEqual(save_contest_state(state, self.path), (False, 'Cannot write file'))
        path = self.write_raw(json.dumps({'name': 'x', 'teams': [], 'problems': []}), 'half.json')
        self.assertEqual(load_contest_state(path), (False, 'Invalid state'))

    def test_rt_save_twice_same_result(self):
        rng = random.Random(5)
        state = good(submissions=[{'minute': rng.randint(0, 99)} for _ in range(10)])
        save_contest_state(state, self.path)
        with open(self.path, encoding='utf-8') as handle:
            first = handle.read()
        save_contest_state(state, self.path)
        with open(self.path, encoding='utf-8') as handle:
            second = handle.read()
        self.assertEqual(second, first)

