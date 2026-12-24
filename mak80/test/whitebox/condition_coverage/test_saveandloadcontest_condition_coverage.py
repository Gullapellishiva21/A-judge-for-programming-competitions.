# White-box testing, technique: condition coverage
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


class TestConditionCoverage(unittest.TestCase):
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

    def test_cc_path_not_text_true(self):
        self.assertEqual(save_contest_state(good(), None)[1], 'Invalid path')

    def test_cc_path_not_text_false_extension_bad(self):
        self.assertEqual(save_contest_state(good(), 'a.csv')[1], 'Invalid path')

    def test_cc_path_not_text_false_extension_good(self):
        self.assertTrue(save_contest_state(good(), self.path)[0])

    def test_cc_load_path_not_text_true(self):
        self.assertEqual(load_contest_state('')[1], 'Invalid path')

    def test_cc_load_path_not_text_false_extension_bad(self):
        self.assertEqual(load_contest_state('a.csv')[1], 'Invalid path')

    def test_cc_load_path_not_text_false_extension_good(self):
        self.assertEqual(load_contest_state(self.path)[1], 'File not found')

    def test_cc_is_text_str_false(self):
        self.assertFalse(_is_text(3))

    def test_cc_is_text_str_true_strip_false(self):
        self.assertFalse(_is_text('   '))

    def test_cc_is_text_str_true_strip_true(self):
        self.assertTrue(_is_text('x'))

    def test_cc_teams_not_list_true(self):
        state = good()
        state['teams'] = 'x'
        self.assertFalse(_check_state(state))

    def test_cc_teams_not_list_false_all_false(self):
        self.assertFalse(_check_state(good(teams=['a', 5])))

    def test_cc_teams_not_list_false_all_true(self):
        self.assertTrue(_check_state(good(teams=['a', 'b'])))

    def test_cc_problems_not_list_true(self):
        state = good()
        state['problems'] = 'x'
        self.assertFalse(_check_state(state))

    def test_cc_problems_not_list_false_all_false(self):
        self.assertFalse(_check_state(good(problems=['a', 5])))

    def test_cc_problems_not_list_false_all_true(self):
        self.assertTrue(_check_state(good(problems=['a', 'b'])))

    def test_cc_submissions_not_list_true(self):
        state = good()
        state['submissions'] = 'x'
        self.assertFalse(_check_state(state))

    def test_cc_submissions_not_list_false_all_false(self):
        state = good()
        state['submissions'] = [{}, 5]
        self.assertFalse(_check_state(state))

    def test_cc_submissions_not_list_false_all_true(self):
        state = good()
        state['submissions'] = [{}, {}]
        self.assertTrue(_check_state(state))

    def test_cc_keys_all_present_true(self):
        self.assertTrue(_check_state(good()))

    def test_cc_keys_all_present_false_first(self):
        state = good()
        del state['name']
        self.assertFalse(_check_state(state))

    def test_cc_keys_all_present_false_last(self):
        state = good()
        del state['submissions']
        self.assertFalse(_check_state(state))

    def test_cc_write_error_oserror(self):
        self.assertEqual(save_contest_state(good(), os.path.join(self.folder.name, 'q', 'a.json'))[1], 'Cannot write file')

    def test_cc_write_error_typeerror(self):
        state = good()
        state['submissions'] = [{'x': {1}}]
        self.assertEqual(save_contest_state(state, self.path)[1], 'Cannot write file')

    def test_cc_write_error_valueerror(self):
        state = good()
        state['submissions'] = [{'x': float('nan')}]
        result = save_contest_state(state, self.path)
        self.assertTrue(result[0] or result[1] == 'Cannot write file')

    def test_cc_write_error_circular(self):
        state = good()
        loop = {}
        loop['self'] = loop
        state['submissions'] = [loop]
        self.assertEqual(save_contest_state(state, self.path)[1], 'Cannot write file')

    def test_cc_load_not_found(self):
        self.assertEqual(load_contest_state(self.path)[1], 'File not found')

    def test_cc_load_json_error(self):
        self.assertEqual(load_contest_state(self.write_raw('}'))[1], 'Invalid JSON')

    def test_cc_load_oserror(self):
        folder = os.path.join(self.folder.name, 'g.json')
        os.mkdir(folder)
        self.assertEqual(load_contest_state(folder)[1], 'Cannot read file')

    def test_cc_check_not_dict_branch(self):
        self.assertFalse(_check_state(None))

    def test_cc_check_missing_key_branch(self):
        self.assertFalse(_check_state({'name': 'x'}))

    def test_cc_check_name_branch(self):
        self.assertFalse(_check_state(good(name=' ')))

    def test_cc_check_submissions_branch(self):
        state = good()
        state['submissions'] = 'x'
        self.assertFalse(_check_state(state))

    def test_cc_save_state_invalid_branch(self):
        self.assertEqual(save_contest_state({}, self.path), (False, 'Invalid state'))

    def test_cc_load_state_invalid_branch(self):
        self.assertEqual(load_contest_state(self.write_raw('[]')), (False, 'Invalid state'))

    def test_cc_load_no_exception(self):
        save_contest_state(good(), self.path)
        self.assertTrue(load_contest_state(self.path)[0])

