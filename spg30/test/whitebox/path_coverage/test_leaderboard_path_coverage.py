"""WHITE-BOX TESTING - Path Coverage (Member D, story D5).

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

from judge.scoring import rank_leaderboard


class TestRankPaths(unittest.TestCase):
    def test_p1_B1T(self):
        self.assertEqual(rank_leaderboard([]), [])

    def test_p2_check_loop_B3T(self):
        self.assertRaises(ValueError, rank_leaderboard, [{"team": "A", "solved": 1}])

    def test_p3_check_loop_B4T(self):
        self.assertRaises(ValueError, rank_leaderboard, [{"team": "A", "solved": 1, "penalty": -3}])

    def test_p4_second_entry_invalid(self):
        self.assertRaises(ValueError, rank_leaderboard, [{"team": "A", "solved": 1, "penalty": 3},
                                                         {"team": "B"}])

    def test_p5_one_entry_B6T(self):
        self.assertEqual(rank_leaderboard([{"team": "A", "solved": 1, "penalty": 3}])[0]["rank"], 1)

    def test_p6_two_entries_B6T_B6T(self):
        ranks = [r["rank"] for r in rank_leaderboard([{"team": "A", "solved": 1, "penalty": 3},
                                                       {"team": "B", "solved": 2, "penalty": 3}])]
        self.assertEqual(ranks, [1, 2])

    def test_p7_two_entries_B6T_B6F(self):
        ranks = [r["rank"] for r in rank_leaderboard([{"team": "A", "solved": 1, "penalty": 3},
                                                       {"team": "B", "solved": 1, "penalty": 3}])]
        self.assertEqual(ranks, [1, 1])


if __name__ == "__main__":
    unittest.main()
