"""WHITE-BOX TESTING - Path Coverage (Member D, story D6).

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

from judge.scoring import is_visible_on_scoreboard


class TestVisibilityPaths(unittest.TestCase):
    def test_p1_B1T(self):
        self.assertRaises(ValueError, is_visible_on_scoreboard, 0, 0, 0, "judge", True)

    def test_p2_B2T(self):
        self.assertRaises(ValueError, is_visible_on_scoreboard, 0, 60, 61, "judge", True)

    def test_p3_B3T(self):
        self.assertRaises(ValueError, is_visible_on_scoreboard, 61, 60, 10, "judge", True)

    def test_p4_B4T(self):
        self.assertTrue(is_visible_on_scoreboard(55, 60, 10, "admin", False))

    def test_p5_B5T(self):
        self.assertTrue(is_visible_on_scoreboard(55, 60, 10, "contestant", True))

    def test_p6_B6T(self):
        self.assertTrue(is_visible_on_scoreboard(55, 60, 0, "contestant", False))

    def test_p7_B7T(self):
        self.assertTrue(is_visible_on_scoreboard(49, 60, 10, "contestant", False))

    def test_p8_B7F(self):
        self.assertFalse(is_visible_on_scoreboard(50, 60, 10, "contestant", False))


if __name__ == "__main__":
    unittest.main()
