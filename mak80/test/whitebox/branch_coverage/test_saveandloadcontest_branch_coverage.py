# White-box testing, technique: branch coverage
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


class TestBranchCoverage(unittest.TestCase):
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

    def test_bc_save_path_not_text(self):
        self.assertEqual(save_contest_state(good(), 5)[1], 'Invalid path')

    def test_bc_save_path_wrong_extension(self):
        self.assertEqual(save_contest_state(good(), 'a.txt')[1], 'Invalid path')

    def test_bc_save_path_valid(self):
        self.assertTrue(save_contest_state(good(), self.path)[0])

    def test_bc_save_state_invalid(self):
        self.assertEqual(save_contest_state({}, self.path)[1], 'Invalid state')

    def test_bc_save_state_valid(self):
        self.assertTrue(save_contest_state(good(), self.path)[0])

    def test_bc_save_write_fails(self):
        self.assertEqual(save_contest_state(good(), os.path.join(self.folder.name, 'a', 'b.json'))[1], 'Cannot write file')

    def test_bc_save_write_works(self):
        self.assertTrue(os.path.exists(self.path) or save_contest_state(good(), self.path)[0])

    def test_bc_save_type_error(self):
        state = good()
        state['submissions'] = [{'x': object()}]
        self.assertEqual(save_contest_state(state, self.path)[1], 'Cannot write file')

    def test_bc_load_path_not_text(self):
        self.assertEqual(load_contest_state(None)[1], 'Invalid path')

    def test_bc_load_path_wrong_extension(self):
        self.assertEqual(load_contest_state('a.txt')[1], 'Invalid path')

    def test_bc_load_path_valid_missing_file(self):
        self.assertEqual(load_contest_state(self.path)[1], 'File not found')

    def test_bc_load_json_error(self):
        self.assertEqual(load_contest_state(self.write_raw('{'))[1], 'Invalid JSON')

    def test_bc_load_os_error(self):
        folder = os.path.join(self.folder.name, 'f.json')
        os.mkdir(folder)
        self.assertEqual(load_contest_state(folder)[1], 'Cannot read file')

    def test_bc_load_state_invalid(self):
        self.assertEqual(load_contest_state(self.write_raw('{}'))[1], 'Invalid state')

    def test_bc_load_state_valid(self):
        save_contest_state(good(), self.path)
        self.assertTrue(load_contest_state(self.path)[0])

    def test_bc_check_not_dict(self):
        self.assertFalse(_check_state('x'))

    def test_bc_check_is_dict(self):
        self.assertTrue(_check_state(good()))

    def test_bc_check_keys_missing(self):
        self.assertFalse(_check_state({'name': 'a', 'teams': [], 'problems': []}))

    def test_bc_check_keys_present(self):
        self.assertTrue(_check_state(good(teams=[], problems=[], submissions=[])))

    def test_bc_check_name_bad(self):
        self.assertFalse(_check_state(good(name=None)))

    def test_bc_check_name_good(self):
        self.assertTrue(_check_state(good(name='x')))

    def test_bc_check_teams_not_list(self):
        state = good()
        state['teams'] = 'ab'
        self.assertFalse(_check_state(state))

    def test_bc_check_teams_item_bad(self):
        self.assertFalse(_check_state(good(teams=['a', ''])))

    def test_bc_check_teams_good(self):
        self.assertTrue(_check_state(good(teams=['a'])))

    def test_bc_check_problems_not_list(self):
        state = good()
        state['problems'] = 'ab'
        self.assertFalse(_check_state(state))

    def test_bc_check_problems_item_bad(self):
        self.assertFalse(_check_state(good(problems=['a', ''])))

    def test_bc_check_problems_good(self):
        self.assertTrue(_check_state(good(problems=['a'])))

    def test_bc_check_submissions_not_list(self):
        state = good()
        state['submissions'] = {}
        self.assertFalse(_check_state(state))

    def test_bc_check_submissions_item_bad(self):
        state = good()
        state['submissions'] = [{}, 1]
        self.assertFalse(_check_state(state))

    def test_bc_check_submissions_good(self):
        self.assertTrue(_check_state(good(submissions=[{}])))

    def test_bc_is_text_both(self):
        self.assertEqual((_is_text('a'), _is_text('')), (True, False))

    def test_bc_all_loop_empty(self):
        self.assertTrue(_check_state(good(teams=[], problems=[], submissions=[])))

