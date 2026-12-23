"""BLACK-BOX TESTING - Combinatorial (pairwise / all-pairs) testing (Member D, story D2).

Technique: each function's inputs are reduced to a few FACTORS with a few
LEVELS. Instead of testing every combination, each table below is a pairwise
(all-pairs) covering array: every pair of levels of any two factors appears in
at least one row. Each row lists the inputs and the expected result taken
from the specification (an exception class for invalid combinations).

Tool: Python unittest with subTest (one sub-result per table row).
"""

import os
import shutil
import tempfile
import unittest

from judge.storage import StorageError, empty_state, load_state, save_state


class TestStoragePairwise(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.folder, ignore_errors=True)

    def path(self, *parts):
        return os.path.join(self.folder, *parts)

    def test_save_state_pairwise(self):
        """Factors: state {valid, missing section, list} x path {.json, .txt} x folder {exists, new}."""
        table = [
            ("valid", "d1.json", False, None), ("valid", "d2.txt", True, ValueError),
            ("missing", "d3.json", True, ValueError), ("missing", "d4.txt", False, ValueError),
            ("list", "d5.json", False, TypeError), ("list", "d6.txt", True, TypeError),
            ("valid", "d7.json", True, None),
        ]
        states = {"valid": empty_state(), "missing": {"users": {}}, "list": []}
        for kind, name, new_folder, error in table:
            target = self.path("new_" + name, name) if new_folder else self.path(name)
            with self.subTest(kind=kind, name=name, new_folder=new_folder):
                if error:
                    with self.assertRaises(error):
                        save_state(states[kind], target)
                else:
                    save_state(states[kind], target)
                    self.assertEqual(load_state(target), empty_state())

    def test_load_state_file_kinds(self):
        """Single factor with 6 levels: every level once."""
        contents = {"missing": None, "empty": "", "valid": '{"version": 1, "data": {}}',
                    "corrupt": "{{", "shape": '{"version": 1}', "version": '{"version": 2, "data": {}}'}
        for kind, text in contents.items():
            target = self.path(kind + ".json")
            if text is not None:
                with open(target, "w") as handle:
                    handle.write(text)
            with self.subTest(kind=kind):
                if kind in ("corrupt", "shape", "version"):
                    with self.assertRaises(StorageError):
                        load_state(target)
                else:
                    self.assertEqual(load_state(target), empty_state())


if __name__ == "__main__":
    unittest.main()
