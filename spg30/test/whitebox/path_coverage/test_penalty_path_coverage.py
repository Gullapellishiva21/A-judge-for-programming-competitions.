"""WHITE-BOX TESTING - Path Coverage (Member D, story D4).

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

from judge.scoring import calculate_penalty


class TestPenaltyPaths(unittest.TestCase):
    def test_p1_B1T(self):
        self.assertRaises(ValueError, calculate_penalty, [], 0, 0)

    def test_p2_B1F_B2T(self):
        self.assertRaises(ValueError, calculate_penalty, [], 0, 9, -1)

    def test_p3_loop_0_iterations(self):
        self.assertEqual(calculate_penalty([], 5, 9), 0)

    def test_p4_loop_1_AC_B5T(self):
        self.assertRaises(ValueError, calculate_penalty, ["AC"], 10, 9)

    def test_p5_loop_1_AC_B5F(self):
        self.assertEqual(calculate_penalty(["AC"], 5, 9), 5)

    def test_p6_loop_1_CE_exit(self):
        self.assertEqual(calculate_penalty(["CE"], 5, 9), 0)

    def test_p7_loop_1_WA_exit(self):
        self.assertEqual(calculate_penalty(["WA"], 5, 9), 0)

    def test_p8_loop_2_WA_then_AC(self):
        self.assertEqual(calculate_penalty(["WA", "AC"], 5, 9), 25)

    def test_p9_loop_2_CE_then_AC(self):
        self.assertEqual(calculate_penalty(["CE", "AC"], 5, 9), 5)


if __name__ == "__main__":
    unittest.main()
