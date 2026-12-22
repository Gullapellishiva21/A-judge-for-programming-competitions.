"""WHITE-BOX TESTING - Path Coverage (Member D, story D7).

Technique: draw each function's control-flow graph and list every
independent path from entry to exit. Loops are bounded to 0, 1 and 2
iterations (the usual "boundary-interior" rule) so the number of paths is
finite. Each test is one path, written as the sequence of decisions taken.

    calculate_submission_score   8 paths
    calculate_penalty            loop bounded -> 9 paths
    rank_leaderboard             loop bounded -> 7 paths
    is_visible_on_scoreboard     8 paths
    classify_problem_difficulty  9 paths
    save_state 5, load_state 7, export_results_csv 7, create_backup 6, restore_backup 3
"""

import os
import shutil
import tempfile
import unittest

from judge.storage import export_results_csv


class TestStoragePaths(unittest.TestCase):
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

    # export_results_csv: 7 paths
    def test_csv_p1_B1T(self):
        self.assertRaises(ValueError, export_results_csv, [], self.p("a"))

    def test_csv_p2_B2T(self):
        self.assertRaises(TypeError, export_results_csv, "x", self.p("a.csv"))

    def test_csv_p3_B4T(self):
        self.assertRaises(ValueError, export_results_csv, [{"rank": 1}], self.p("a.csv"))

    def test_csv_p4_empty_B5F_B6T(self):
        self.assertEqual(export_results_csv([], self.p("a.csv")), 0)

    def test_csv_p5_empty_B5F_B6F(self):
        self.assertEqual(export_results_csv([], self.p("a.csv"), False), 0)

    def test_csv_p6_one_row_B5T_B6T(self):
        row = {"rank": 1, "team": "A", "solved": 1, "penalty": 1, "points": 1}
        self.assertEqual(export_results_csv([row], self.p("n", "a.csv")), 1)

    def test_csv_p7_two_rows_B6F(self):
        row = {"rank": 1, "team": "A", "solved": 1, "penalty": 1, "points": 1}
        self.assertEqual(export_results_csv([row, row], self.p("a.csv"), False), 2)


if __name__ == "__main__":
    unittest.main()
