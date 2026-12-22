"""WHITE-BOX TESTING - Statement Coverage (Member D, story D1).

Technique: read the code and choose the SMALLEST set of tests that makes every
statement execute at least once. Each test's comment lists which statements
(by the B# decision labels in judge/scoring.py and judge/storage.py) it reaches.
Goal: 100% statement coverage, measured with coverage.py.
"""

import os
import shutil
import tempfile
import unittest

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


if __name__ == "__main__":
    unittest.main()
