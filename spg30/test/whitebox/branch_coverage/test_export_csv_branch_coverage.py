"""WHITE-BOX TESTING - Branch (decision) Coverage (Member D, story D7).

Technique: every decision B# in the code must be taken both ways (True and
False) at least once, including loop decisions (loop entered / loop skipped).
Test names give the decision and outcome, e.g. b3_true / b3_false.
Measured with ``coverage run --branch``.
"""

import os
import shutil
import tempfile
import unittest

from judge.storage import export_results_csv


class TestStorageBranches(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.folder, ignore_errors=True)

    def p(self, *parts):
        return os.path.join(self.folder, *parts)

    def write(self, name, text):
        with open(self.p(name), "w") as handle:
            handle.write(text)
        return self.p(name)

    # export_results_csv
    def test_csv_b1_true(self):
        self.assertRaises(ValueError, export_results_csv, [], None)

    def test_csv_b2_true(self):
        self.assertRaises(TypeError, export_results_csv, (), self.p("r.csv"))

    def test_csv_b4_true(self):
        self.assertRaises(ValueError, export_results_csv, [{"team": "A"}], self.p("r.csv"))

    def test_csv_b5_true_b6_true(self):
        row = {"rank": 1, "team": "A", "solved": 0, "penalty": 0, "points": 0}
        self.assertEqual(export_results_csv([row], self.p("new", "r.csv")), 1)

    def test_csv_b5_false_b6_false_b3_skipped(self):
        self.assertEqual(export_results_csv([], self.p("r.csv"), include_header=False), 0)
        with open(self.p("r.csv")) as handle:
            self.assertEqual(handle.read(), "")


if __name__ == "__main__":
    unittest.main()
