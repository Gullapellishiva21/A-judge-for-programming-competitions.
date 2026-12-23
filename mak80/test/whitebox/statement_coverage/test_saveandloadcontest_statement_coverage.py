# White-box testing, technique: statement coverage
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


class TestStatementCoverage(unittest.TestCase):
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

    def test_sc_save_invalid_path(self):
        self.assertEqual(save_contest_state(good(), ''), (False, 'Invalid path'))

    def test_sc_save_invalid_state(self):
        self.assertEqual(save_contest_state(None, self.path), (False, 'Invalid state'))

    def test_sc_save_cannot_write(self):
        self.assertEqual(save_contest_state(good(), os.path.join(self.folder.name, 'no', 'x.json')), (False, 'Cannot write file'))

    def test_sc_save_success(self):
        self.assertEqual(save_contest_state(good(), self.path), (True, self.path))

    def test_sc_load_invalid_path(self):
        self.assertEqual(load_contest_state(None), (False, 'Invalid path'))

    def test_sc_load_file_not_found(self):
        self.assertEqual(load_contest_state(self.path), (False, 'File not found'))

    def test_sc_load_invalid_json(self):
        self.assertEqual(load_contest_state(self.write_raw('x')), (False, 'Invalid JSON'))

    def test_sc_load_cannot_read(self):
        folder = os.path.join(self.folder.name, 'd.json')
        os.mkdir(folder)
        self.assertEqual(load_contest_state(folder), (False, 'Cannot read file'))

    def test_sc_load_invalid_state(self):
        self.assertEqual(load_contest_state(self.write_raw('[]')), (False, 'Invalid state'))

    def test_sc_load_success(self):
        save_contest_state(good(), self.path)
        self.assertEqual(load_contest_state(self.path), (True, good()))

    def test_sc_check_not_dict(self):
        self.assertFalse(_check_state([]))

    def test_sc_check_missing_key(self):
        self.assertFalse(_check_state({'name': 'a'}))

    def test_sc_check_bad_name(self):
        self.assertFalse(_check_state(good(name='')))

    def test_sc_check_bad_teams(self):
        self.assertFalse(_check_state(good(teams=[1])))

    def test_sc_check_bad_problems(self):
        self.assertFalse(_check_state(good(problems=[1])))

    def test_sc_check_bad_submissions(self):
        state = good()
        state['submissions'] = [1]
        self.assertFalse(_check_state(state))

    def test_sc_check_good(self):
        self.assertTrue(_check_state(good()))

    def test_sc_is_text_true(self):
        self.assertTrue(_is_text('a'))

    def test_sc_is_text_false(self):
        self.assertFalse(_is_text(' '))

