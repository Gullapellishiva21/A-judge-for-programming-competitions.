# Black-box testing, technique: boundary value analysis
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


class TestBoundaryValue(unittest.TestCase):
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

    def test_bv_name_one_char(self):
        self.assertTrue(save_contest_state(good(name='a'), self.path)[0])

    def test_bv_name_one_space(self):
        self.assertEqual(save_contest_state(good(name=' '), self.path), (False, 'Invalid state'))

    def test_bv_name_empty(self):
        self.assertEqual(save_contest_state(good(name=''), self.path), (False, 'Invalid state'))

    def test_bv_teams_empty_list(self):
        self.assertTrue(save_contest_state(good(teams=[]), self.path)[0])

    def test_bv_teams_one(self):
        self.assertTrue(save_contest_state(good(teams=['a']), self.path)[0])

    def test_bv_teams_last_item_blank(self):
        self.assertEqual(save_contest_state(good(teams=['a', 'b', ' ']), self.path), (False, 'Invalid state'))

    def test_bv_teams_first_item_blank(self):
        self.assertEqual(save_contest_state(good(teams=[' ', 'b']), self.path), (False, 'Invalid state'))

    def test_bv_problems_empty_list(self):
        self.assertTrue(save_contest_state(good(problems=[]), self.path)[0])

    def test_bv_problems_one(self):
        self.assertTrue(save_contest_state(good(problems=['A']), self.path)[0])

    def test_bv_problems_last_item_not_text(self):
        state = good()
        state['problems'] = ['A', 7]
        self.assertEqual(save_contest_state(state, self.path), (False, 'Invalid state'))

    def test_bv_submissions_empty_list(self):
        self.assertTrue(save_contest_state(good(submissions=[]), self.path)[0])

    def test_bv_submissions_one_empty_dict(self):
        self.assertTrue(save_contest_state(good(submissions=[{}]), self.path)[0])

    def test_bv_submissions_last_item_not_dict(self):
        state = good()
        state['submissions'] = [{}, {}, 'x']
        self.assertEqual(save_contest_state(state, self.path), (False, 'Invalid state'))

    def test_bv_path_only_extension(self):
        path = os.path.join(self.folder.name, '.json')
        self.assertEqual(save_contest_state(good(), path), (True, path))

    def test_bv_path_json_without_dot(self):
        self.assertEqual(save_contest_state(good(), 'json'), (False, 'Invalid path'))

    def test_bv_path_json_with_extra_letter(self):
        self.assertEqual(save_contest_state(good(), 'a.jsonx'), (False, 'Invalid path'))

    def test_bv_path_dot_json_missing_letter(self):
        self.assertEqual(save_contest_state(good(), 'a.jso'), (False, 'Invalid path'))

    def test_bv_path_trailing_space_after_extension(self):
        result = save_contest_state(good(), self.path + ' ')
        self.assertEqual(result, (True, self.path))

    def test_bv_path_one_space(self):
        self.assertEqual(save_contest_state(good(), ' '), (False, 'Invalid path'))

    def test_bv_path_one_char_name(self):
        path = os.path.join(self.folder.name, 'a.json')
        self.assertEqual(save_contest_state(good(), path), (True, path))

    def test_bv_load_file_with_only_braces(self):
        path = self.write_raw('{}')
        self.assertEqual(load_contest_state(path), (False, 'Invalid state'))

    def test_bv_load_file_one_byte(self):
        path = self.write_raw('{')
        self.assertEqual(load_contest_state(path), (False, 'Invalid JSON'))

    def test_bv_load_file_null(self):
        path = self.write_raw('null')
        self.assertEqual(load_contest_state(path), (False, 'Invalid state'))

    def test_bv_load_smallest_valid(self):
        path = self.write_raw(json.dumps({'name': 'x', 'teams': [], 'problems': [], 'submissions': []}))
        self.assertTrue(load_contest_state(path)[0])

    def test_bv_load_one_key_missing(self):
        path = self.write_raw(json.dumps({'name': 'x', 'teams': [], 'submissions': []}))
        self.assertEqual(load_contest_state(path), (False, 'Invalid state'))

    def test_bv_save_folder_missing_boundary(self):
        path = os.path.join(self.folder.name, 'gone', 'a.json')
        self.assertEqual(save_contest_state(good(), path), (False, 'Cannot write file'))

    def test_bv_save_value_not_serialisable_boundary(self):
        state = good(submissions=[{'k': {1}}])
        self.assertEqual(save_contest_state(state, self.path), (False, 'Cannot write file'))

    def test_bv_load_path_none_boundary(self):
        self.assertEqual(load_contest_state(None), (False, 'Invalid path'))

    def test_bv_load_path_wrong_extension_boundary(self):
        self.assertEqual(load_contest_state('a.jsonx'), (False, 'Invalid path'))

    def test_bv_load_file_missing_boundary(self):
        self.assertEqual(load_contest_state(os.path.join(self.folder.name, 'none.json')), (False, 'File not found'))

    def test_bv_load_folder_boundary(self):
        folder = os.path.join(self.folder.name, 'dir.json')
        os.mkdir(folder)
        self.assertEqual(load_contest_state(folder), (False, 'Cannot read file'))

    def test_bv_required_keys_constant(self):
        self.assertEqual(REQUIRED_KEYS, ('name', 'teams', 'problems', 'submissions'))

    def test_bv_large_state(self):
        state = good(teams=['t%d' % i for i in range(500)], submissions=[{'minute': i} for i in range(500)])
        save_contest_state(state, self.path)
        self.assertEqual(ok(load_contest_state(self.path)), state)

