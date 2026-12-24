# Black-box testing, technique: category partition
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


class TestCategoryPartition(unittest.TestCase):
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

    def test_cp_save_path_none(self):
        self.assertEqual(save_contest_state(good(), None), (False, 'Invalid path'))

    def test_cp_load_path_none(self):
        self.assertEqual(load_contest_state(None), (False, 'Invalid path'))

    def test_cp_save_path_empty(self):
        self.assertEqual(save_contest_state(good(), ''), (False, 'Invalid path'))

    def test_cp_load_path_empty(self):
        self.assertEqual(load_contest_state(''), (False, 'Invalid path'))

    def test_cp_save_path_blank(self):
        self.assertEqual(save_contest_state(good(), '   '), (False, 'Invalid path'))

    def test_cp_load_path_blank(self):
        self.assertEqual(load_contest_state('   '), (False, 'Invalid path'))

    def test_cp_save_path_int(self):
        self.assertEqual(save_contest_state(good(), 5), (False, 'Invalid path'))

    def test_cp_load_path_int(self):
        self.assertEqual(load_contest_state(5), (False, 'Invalid path'))

    def test_cp_save_path_list(self):
        self.assertEqual(save_contest_state(good(), []), (False, 'Invalid path'))

    def test_cp_load_path_list(self):
        self.assertEqual(load_contest_state([]), (False, 'Invalid path'))

    def test_cp_save_path_no_extension(self):
        self.assertEqual(save_contest_state(good(), 'state'), (False, 'Invalid path'))

    def test_cp_load_path_no_extension(self):
        self.assertEqual(load_contest_state('state'), (False, 'Invalid path'))

    def test_cp_save_path_txt(self):
        self.assertEqual(save_contest_state(good(), 'state.txt'), (False, 'Invalid path'))

    def test_cp_load_path_txt(self):
        self.assertEqual(load_contest_state('state.txt'), (False, 'Invalid path'))

    def test_cp_save_path_json_in_middle(self):
        self.assertEqual(save_contest_state(good(), 'state.json.bak'), (False, 'Invalid path'))

    def test_cp_load_path_json_in_middle(self):
        self.assertEqual(load_contest_state('state.json.bak'), (False, 'Invalid path'))

    def test_cp_save_path_no_dot(self):
        self.assertEqual(save_contest_state(good(), 'statejson'), (False, 'Invalid path'))

    def test_cp_load_path_no_dot(self):
        self.assertEqual(load_contest_state('statejson'), (False, 'Invalid path'))

    def test_cp_state_none(self):
        self.assertEqual(save_contest_state(None, self.path), (False, 'Invalid state'))

    def test_cp_state_string(self):
        self.assertEqual(save_contest_state('abc', self.path), (False, 'Invalid state'))

    def test_cp_state_list(self):
        self.assertEqual(save_contest_state([], self.path), (False, 'Invalid state'))

    def test_cp_state_tuple(self):
        self.assertEqual(save_contest_state((), self.path), (False, 'Invalid state'))

    def test_cp_state_int(self):
        self.assertEqual(save_contest_state(5, self.path), (False, 'Invalid state'))

    def test_cp_state_empty_dict(self):
        self.assertEqual(save_contest_state({}, self.path), (False, 'Invalid state'))

    def test_cp_missing_key_name(self):
        state = good()
        del state['name']
        self.assertEqual(save_contest_state(state, self.path), (False, 'Invalid state'))

    def test_cp_missing_key_teams(self):
        state = good()
        del state['teams']
        self.assertEqual(save_contest_state(state, self.path), (False, 'Invalid state'))

    def test_cp_missing_key_problems(self):
        state = good()
        del state['problems']
        self.assertEqual(save_contest_state(state, self.path), (False, 'Invalid state'))

    def test_cp_missing_key_submissions(self):
        state = good()
        del state['submissions']
        self.assertEqual(save_contest_state(state, self.path), (False, 'Invalid state'))

    def test_cp_name_none(self):
        state = good()
        state['name'] = None
        self.assertEqual(save_contest_state(state, self.path), (False, 'Invalid state'))

    def test_cp_name_empty(self):
        state = good()
        state['name'] = ''
        self.assertEqual(save_contest_state(state, self.path), (False, 'Invalid state'))

    def test_cp_name_blank(self):
        state = good()
        state['name'] = '  '
        self.assertEqual(save_contest_state(state, self.path), (False, 'Invalid state'))

    def test_cp_name_int(self):
        state = good()
        state['name'] = 5
        self.assertEqual(save_contest_state(state, self.path), (False, 'Invalid state'))

    def test_cp_name_list(self):
        state = good()
        state['name'] = ['x']
        self.assertEqual(save_contest_state(state, self.path), (False, 'Invalid state'))

    def test_cp_teams_none(self):
        state = good()
        state['teams'] = None
        self.assertEqual(save_contest_state(state, self.path), (False, 'Invalid state'))

    def test_cp_problems_none(self):
        state = good()
        state['problems'] = None
        self.assertEqual(save_contest_state(state, self.path), (False, 'Invalid state'))

    def test_cp_teams_string(self):
        state = good()
        state['teams'] = 'red'
        self.assertEqual(save_contest_state(state, self.path), (False, 'Invalid state'))

    def test_cp_problems_string(self):
        state = good()
        state['problems'] = 'red'
        self.assertEqual(save_contest_state(state, self.path), (False, 'Invalid state'))

    def test_cp_teams_dict(self):
        state = good()
        state['teams'] = {}
        self.assertEqual(save_contest_state(state, self.path), (False, 'Invalid state'))

    def test_cp_problems_dict(self):
        state = good()
        state['problems'] = {}
        self.assertEqual(save_contest_state(state, self.path), (False, 'Invalid state'))

    def test_cp_teams_tuple(self):
        state = good()
        state['teams'] = ('a',)
        self.assertEqual(save_contest_state(state, self.path), (False, 'Invalid state'))

    def test_cp_problems_tuple(self):
        state = good()
        state['problems'] = ('a',)
        self.assertEqual(save_contest_state(state, self.path), (False, 'Invalid state'))

    def test_cp_teams_blank_item(self):
        state = good()
        state['teams'] = ['a', ' ']
        self.assertEqual(save_contest_state(state, self.path), (False, 'Invalid state'))

    def test_cp_problems_blank_item(self):
        state = good()
        state['problems'] = ['a', ' ']
        self.assertEqual(save_contest_state(state, self.path), (False, 'Invalid state'))

    def test_cp_teams_int_item(self):
        state = good()
        state['teams'] = ['a', 5]
        self.assertEqual(save_contest_state(state, self.path), (False, 'Invalid state'))

    def test_cp_problems_int_item(self):
        state = good()
        state['problems'] = ['a', 5]
        self.assertEqual(save_contest_state(state, self.path), (False, 'Invalid state'))

    def test_cp_teams_none_item(self):
        state = good()
        state['teams'] = [None]
        self.assertEqual(save_contest_state(state, self.path), (False, 'Invalid state'))

    def test_cp_problems_none_item(self):
        state = good()
        state['problems'] = [None]
        self.assertEqual(save_contest_state(state, self.path), (False, 'Invalid state'))

    def test_cp_submissions_none(self):
        state = good()
        state['submissions'] = None
        self.assertEqual(save_contest_state(state, self.path), (False, 'Invalid state'))

    def test_cp_submissions_string(self):
        state = good()
        state['submissions'] = 'x'
        self.assertEqual(save_contest_state(state, self.path), (False, 'Invalid state'))

    def test_cp_submissions_dict(self):
        state = good()
        state['submissions'] = {}
        self.assertEqual(save_contest_state(state, self.path), (False, 'Invalid state'))

    def test_cp_submissions_tuple(self):
        state = good()
        state['submissions'] = ({},)
        self.assertEqual(save_contest_state(state, self.path), (False, 'Invalid state'))

    def test_cp_submissions_int_item(self):
        state = good()
        state['submissions'] = [5]
        self.assertEqual(save_contest_state(state, self.path), (False, 'Invalid state'))

    def test_cp_submissions_string_item(self):
        state = good()
        state['submissions'] = ['a']
        self.assertEqual(save_contest_state(state, self.path), (False, 'Invalid state'))

    def test_cp_submissions_list_item(self):
        state = good()
        state['submissions'] = [[]]
        self.assertEqual(save_contest_state(state, self.path), (False, 'Invalid state'))

    def test_cp_save_valid(self):
        self.assertEqual(save_contest_state(good(), self.path), (True, self.path))
        self.assertTrue(os.path.exists(self.path))

    def test_cp_save_file_is_json(self):
        save_contest_state(good(), self.path)
        with open(self.path, encoding='utf-8') as handle:
            self.assertEqual(json.load(handle), good())

    def test_cp_save_uppercase_extension(self):
        path = os.path.join(self.folder.name, 'STATE.JSON')
        self.assertEqual(save_contest_state(good(), path), (True, path))

    def test_cp_save_padded_path_is_stripped(self):
        result = save_contest_state(good(), '  ' + self.path + '  ')
        self.assertEqual(result, (True, self.path))

    def test_cp_save_missing_folder(self):
        path = os.path.join(self.folder.name, 'nofolder', 'state.json')
        self.assertEqual(save_contest_state(good(), path), (False, 'Cannot write file'))

    def test_cp_save_not_serialisable(self):
        state = good()
        state['submissions'] = [{'bad': {1, 2}}]
        self.assertEqual(save_contest_state(state, self.path), (False, 'Cannot write file'))

    def test_cp_save_overwrites_old_file(self):
        save_contest_state(good(name='Old'), self.path)
        save_contest_state(good(name='New'), self.path)
        self.assertEqual(ok(load_contest_state(self.path))['name'], 'New')

    def test_cp_save_does_not_change_state(self):
        state = good()
        save_contest_state(state, self.path)
        self.assertEqual(state, good())

    def test_cp_save_extra_keys_kept(self):
        state = good()
        state['notes'] = 'hello'
        save_contest_state(state, self.path)
        self.assertEqual(ok(load_contest_state(self.path))['notes'], 'hello')

    def test_cp_load_valid(self):
        save_contest_state(good(), self.path)
        self.assertEqual(load_contest_state(self.path), (True, good()))

    def test_cp_load_padded_path(self):
        save_contest_state(good(), self.path)
        self.assertEqual(load_contest_state('  ' + self.path + ' '), (True, good()))

    def test_cp_load_missing_file(self):
        self.assertEqual(load_contest_state(self.path), (False, 'File not found'))

    def test_cp_load_bad_json(self):
        path = self.write_raw('{not json')
        self.assertEqual(load_contest_state(path), (False, 'Invalid JSON'))

    def test_cp_load_empty_file(self):
        path = self.write_raw('')
        self.assertEqual(load_contest_state(path), (False, 'Invalid JSON'))

    def test_cp_load_json_list(self):
        path = self.write_raw('[1, 2]')
        self.assertEqual(load_contest_state(path), (False, 'Invalid state'))

    def test_cp_load_json_number(self):
        path = self.write_raw('5')
        self.assertEqual(load_contest_state(path), (False, 'Invalid state'))

    def test_cp_load_json_missing_key(self):
        path = self.write_raw(json.dumps({'name': 'x', 'teams': [], 'problems': []}))
        self.assertEqual(load_contest_state(path), (False, 'Invalid state'))

    def test_cp_load_json_wrong_type(self):
        path = self.write_raw(json.dumps({'name': 'x', 'teams': 'a', 'problems': [], 'submissions': []}))
        self.assertEqual(load_contest_state(path), (False, 'Invalid state'))

    def test_cp_load_folder_instead_of_file(self):
        folder = os.path.join(self.folder.name, 'folder.json')
        os.mkdir(folder)
        self.assertEqual(load_contest_state(folder), (False, 'Cannot read file'))

    def test_cp_roundtrip_empty_lists(self):
        state = good(teams=(), problems=(), submissions=())
        save_contest_state(state, self.path)
        self.assertEqual(ok(load_contest_state(self.path)), state)

    def test_cp_roundtrip_many_submissions(self):
        state = good(submissions=[{'team': 'red', 'problem': 'A', 'minute': i} for i in range(20)])
        save_contest_state(state, self.path)
        self.assertEqual(ok(load_contest_state(self.path)), state)

    def test_cp_roundtrip_unicode_name(self):
        state = good(name='Cup \u00e9\u4e2d')
        save_contest_state(state, self.path)
        self.assertEqual(ok(load_contest_state(self.path))['name'], 'Cup \u00e9\u4e2d')

