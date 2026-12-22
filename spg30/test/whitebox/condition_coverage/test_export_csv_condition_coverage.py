"""WHITE-BOX TESTING - Condition Coverage / MC/DC (Member D, story D7).

Technique: Modified Condition/Decision Coverage. Every COMPOUND decision
(one with ``and`` / ``or``) is listed with its atomic conditions c1, c2, ...
For each condition we include a pair of tests where ONLY that condition
changes and the decision outcome changes with it, showing that the condition
independently affects the decision. Python short-circuits, so "-" marks a
condition that is not evaluated.

For an OR of n conditions the MC/DC set is: all False, plus each single one True.
For an AND of 2 conditions the set is: (T,T), (F,-), (T,F).
"""

import os
import shutil
import tempfile
import unittest

from judge.storage import export_results_csv


class TestStorageMCDC(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.folder, ignore_errors=True)

    def p(self, *parts):
        return os.path.join(self.folder, *parts)

    # load_state B4: c1 = payload not dict OR c2 = payload["data"] not dict
    def _write(self, name, text):
        with open(self.p(name), "w") as handle:
            handle.write(text)
        return self.p(name)

    # export_results_csv B1 (same shape as save B2) and B5 (same as save B4)
    def test_csv_b1_c1_true(self):
        self.assertRaises(ValueError, export_results_csv, [], 7)

    def test_csv_b1_c1_false_c2_true(self):
        self.assertRaises(ValueError, export_results_csv, [], self.p("r.json"))

    def test_csv_b1_false_b5_c1_true_c2_true(self):
        self.assertEqual(export_results_csv([], self.p("o", "r.csv")), 0)

    def test_csv_b5_c1_true_c2_false(self):
        self.assertEqual(export_results_csv([], self.p("r.csv"), False), 0)

    def test_csv_b5_c1_false(self):
        cwd = os.getcwd()
        os.chdir(self.folder)
        try:
            self.assertEqual(export_results_csv([], "r2.csv"), 0)
        finally:
            os.chdir(cwd)

    def test_csv_single_conditions(self):
        self.assertRaises(TypeError, export_results_csv, None, self.p("r.csv"))      # B2
        self.assertRaises(ValueError, export_results_csv, [{}], self.p("r.csv"))     # B4


if __name__ == "__main__":
    unittest.main()
