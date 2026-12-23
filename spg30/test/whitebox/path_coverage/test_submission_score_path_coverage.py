"""WHITE-BOX TESTING - Path Coverage (Member D, story D3).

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

import unittest

from judge.scoring import calculate_submission_score


class TestScorePaths(unittest.TestCase):
    def test_p1_B1T(self):
        self.assertRaises(ValueError, calculate_submission_score, "X", 0, 1, 1)

    def test_p2_B1F_B2T(self):
        self.assertRaises(ValueError, calculate_submission_score, "WA", 0, 0, 1)

    def test_p3_B1F_B2F_B3T(self):
        self.assertRaises(ValueError, calculate_submission_score, "WA", 2, 1, 1)

    def test_p4_B3F_B4T(self):
        self.assertRaises(ValueError, calculate_submission_score, "WA", 1, 1, 0)

    def test_p5_B4F_B5T(self):
        self.assertEqual(calculate_submission_score("CE", 0, 1, 50), 0.0)

    def test_p6_B5F_B6T_B7T(self):
        self.assertRaises(ValueError, calculate_submission_score, "AC", 0, 1, 50)

    def test_p7_B6T_B7F(self):
        self.assertEqual(calculate_submission_score("AC", 1, 1, 50), 50.0)

    def test_p8_B6F(self):
        self.assertEqual(calculate_submission_score("RE", 1, 4, 50), 12.5)


if __name__ == "__main__":
    unittest.main()
