# White-box testing, technique: symbolic execution and concolic testing
# Tool: unittest (coverage.py for coverage). Function under test: save_contest_state, load_contest_state in saveandloadcontest.py
# Each test states its input and expected result; run to see the actual result.

import json
import os
import tempfile
import unittest
from mak80.saveandloadcontest import save_contest_state, load_contest_state, _check_state, _is_text, REQUIRED_KEYS


def good(name="Spring Cup", teams=("red", "blue"), problems=("A", "B"), submissions=({"team": "red", "problem": "A", "minute": 5},)):
    return {"name": name, "teams": list(teams), "problems": list(problems), "submissions": [dict(s) for s in submissions]}


def ok(result):
    assert result[0] is True, result
    return result[1]


class TestSymbolicExecution(unittest.TestCase):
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

    def test_path_save_s1_path_invalid(self):
        self.assertEqual(save_contest_state(good(), 7), (False, 'Invalid path'))

    def test_path_save_s2_path_wrong_extension(self):
        self.assertEqual(save_contest_state(good(), 'state.txt'), (False, 'Invalid path'))

    def test_path_save_s3_state_invalid(self):
        self.assertEqual(save_contest_state({'name': 'x'}, self.path), (False, 'Invalid state'))

    def test_path_save_s4_write_error(self):
        self.assertEqual(save_contest_state(good(), os.path.join(self.folder.name, 'z', 's.json')), (False, 'Cannot write file'))

    def test_path_save_s5_success(self):
        self.assertEqual(save_contest_state(good(), self.path), (True, self.path))

    def test_path_load_l1_path_invalid(self):
        self.assertEqual(load_contest_state(7), (False, 'Invalid path'))

    def test_path_load_l2_path_wrong_extension(self):
        self.assertEqual(load_contest_state('state.txt'), (False, 'Invalid path'))

    def test_path_load_l3_file_not_found(self):
        self.assertEqual(load_contest_state(self.path), (False, 'File not found'))

    def test_path_load_l4_invalid_json(self):
        self.assertEqual(load_contest_state(self.write_raw('[')), (False, 'Invalid JSON'))

    def test_path_load_l5_cannot_read(self):
        folder = os.path.join(self.folder.name, 'h.json')
        os.mkdir(folder)
        self.assertEqual(load_contest_state(folder), (False, 'Cannot read file'))

    def test_path_load_l6_state_invalid(self):
        self.assertEqual(load_contest_state(self.write_raw('{"name": "x"}')), (False, 'Invalid state'))

    def test_path_load_l7_success(self):
        save_contest_state(good(), self.path)
        self.assertEqual(load_contest_state(self.path), (True, good()))

    def test_path_check_c1_not_dict(self):
        self.assertFalse(_check_state(3))

    def test_path_check_c2_missing_key(self):
        self.assertFalse(_check_state({'name': 'x', 'teams': []}))

    def test_path_check_c3_name_invalid(self):
        self.assertFalse(_check_state(good(name=3)))

    def test_path_check_c4_teams_invalid(self):
        self.assertFalse(_check_state(good(teams=[3])))

    def test_path_check_c5_problems_invalid(self):
        self.assertFalse(_check_state(good(problems=[3])))

    def test_path_check_c6_submissions_invalid(self):
        state = good()
        state['submissions'] = [3]
        self.assertFalse(_check_state(state))

    def test_path_check_c7_valid(self):
        self.assertTrue(_check_state(good()))

    def test_concolic_run_1_path_json_then_negate(self):
        self.assertTrue(save_contest_state(good(), self.path)[0])
        self.assertFalse(save_contest_state(good(), self.path[:-5] + '.txt')[0])

    def test_concolic_run_2_state_valid_then_remove_key(self):
        state = good()
        self.assertTrue(save_contest_state(state, self.path)[0])
        del state['teams']
        self.assertFalse(save_contest_state(state, self.path)[0])

    def test_concolic_run_3_file_exists_then_remove(self):
        save_contest_state(good(), self.path)
        self.assertTrue(load_contest_state(self.path)[0])
        os.remove(self.path)
        self.assertEqual(load_contest_state(self.path), (False, 'File not found'))

    def test_concolic_run_4_json_valid_then_corrupt(self):
        save_contest_state(good(), self.path)
        self.assertTrue(load_contest_state(self.path)[0])
        with open(self.path, 'a', encoding='utf-8') as handle:
            handle.write('}')
        self.assertEqual(load_contest_state(self.path), (False, 'Invalid JSON'))

