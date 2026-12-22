"""WHITE-BOX TESTING - Path Coverage (Member D, story D9).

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

from judge.scoring import classify_problem_difficulty


class TestDifficultyPaths(unittest.TestCase):
    def test_p1_B1T(self):
        self.assertRaises(ValueError, classify_problem_difficulty, 0, 0, 0, -3)

    def test_p2_B2T(self):
        self.assertRaises(ValueError, classify_problem_difficulty, 0, -3, 0, 3)

    def test_p3_B3T(self):
        self.assertRaises(ValueError, classify_problem_difficulty, 4, 3, 0, 3)

    def test_p4_B4T(self):
        self.assertRaises(ValueError, classify_problem_difficulty, 1, 3, 2, 3)

    def test_p5_B5T(self):
        self.assertEqual(classify_problem_difficulty(0, 0, 0, 3), "Unattempted")

    def test_p6_B6T(self):
        self.assertEqual(classify_problem_difficulty(4, 6, 4, 4), "Easy")

    def test_p7_B7T(self):
        self.assertEqual(classify_problem_difficulty(2, 6, 2, 4), "Medium")

    def test_p8_B8T(self):
        self.assertEqual(classify_problem_difficulty(1, 6, 1, 4), "Hard")

    def test_p9_B8F(self):
        self.assertEqual(classify_problem_difficulty(0, 6, 0, 4), "Unsolved")


if __name__ == "__main__":
    unittest.main()
