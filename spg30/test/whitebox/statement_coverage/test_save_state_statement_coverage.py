"""WHITE-BOX TESTING - Statement Coverage (Member D, story D1).

Technique: read the code and choose the SMALLEST set of tests that makes every
statement execute at least once. Each test's comment lists which statements
(by the B# decision labels in judge/scoring.py and judge/storage.py) it reaches.
Goal: 100% statement coverage, measured with coverage.py.
"""

import json
import os
import shutil
import tempfile
import unittest
from unittest import mock

from judge.storage import empty_state, save_state


class TestStorageStatements(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.folder, ignore_errors=True)

    def p(self, *parts):
        return os.path.join(self.folder, *parts)

    def test_save_state(self):                        # B1, B2, B3 raise; B4 makedirs; write
        self.assertRaises(TypeError, save_state, [], self.p("a.json"))
        self.assertRaises(ValueError, save_state, {}, self.p("a.txt"))
        self.assertRaises(ValueError, save_state, {}, self.p("a.json"))
        self.assertGreater(save_state(empty_state(), self.p("new", "a.json")), 0)

    def test_save_writes_temp_file_then_renames(self):
        path = os.path.join(self.folder, "safe.json")
        save_state(empty_state(), path)
        with open(path, encoding="utf-8") as handle:
            old_text = handle.read()
        new_state = empty_state()
        new_state["users"]["alice"] = {"role": "contestant"}
        # stop at the rename: the new data must be in the .tmp file, the old file untouched
        with mock.patch("judge.storage.os.replace", side_effect=OSError("crash")) as rename:
            self.assertRaises(OSError, save_state, new_state, path)
        rename.assert_called_once_with(path + ".tmp", path)
        with open(path, encoding="utf-8") as handle:
            self.assertEqual(handle.read(), old_text)
        with open(path + ".tmp", encoding="utf-8") as handle:
            self.assertEqual(json.load(handle)["data"], new_state)
        # without the crash the rename happens and no .tmp file is left
        save_state(new_state, path)
        with open(path, encoding="utf-8") as handle:
            self.assertEqual(json.load(handle)["data"], new_state)
        self.assertFalse(os.path.exists(path + ".tmp"))


if __name__ == "__main__":
    unittest.main()
