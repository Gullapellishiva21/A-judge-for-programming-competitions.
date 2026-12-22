"""WHITE-BOX TESTING - Statement Coverage (Member D, story D7).

Technique: read the code and choose the SMALLEST set of tests that makes every
statement execute at least once. Each test's comment lists which statements
(by the B# decision labels in judge/scoring.py and judge/storage.py) it reaches.
Goal: 100% statement coverage, measured with coverage.py.
"""

import os
import shutil
import tempfile
import unittest

from judge.storage import export_results_csv


class TestStorageStatements(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.folder, ignore_errors=True)

    def p(self, *parts):
        return os.path.join(self.folder, *parts)

    def test_export(self):                            # B1, B2, B4 raise; B5 makedirs; B6 header; rows
        row = {"rank": 1, "team": "A", "solved": 1, "penalty": 1, "points": 1}
        self.assertRaises(ValueError, export_results_csv, [], self.p("a.txt"))
        self.assertRaises(TypeError, export_results_csv, {}, self.p("a.csv"))
        self.assertRaises(ValueError, export_results_csv, [{}], self.p("a.csv"))
        self.assertEqual(export_results_csv([row], self.p("out", "a.csv")), 1)


if __name__ == "__main__":
    unittest.main()
