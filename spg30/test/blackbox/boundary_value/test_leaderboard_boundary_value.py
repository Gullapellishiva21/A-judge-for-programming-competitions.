"""BLACK-BOX TESTING - Boundary Value Analysis (Member D, story D5).

Technique: for every numeric or size limit in the specification we test the
value just BELOW the boundary, ON the boundary and just ABOVE it
(off-point / on-point / in-point). Comments name the boundary being tested.

Tool: Python unittest (run with coverage.py).
"""

import unittest

from judge.scoring import rank_leaderboard


class TestRankingBoundaries(unittest.TestCase):
    # boundary: list size 0 / 1 / 2
    def test_size_zero(self):
        self.assertEqual(rank_leaderboard([]), [])

    def test_size_one(self):
        self.assertEqual(rank_leaderboard([{"team": "A", "solved": 0, "penalty": 0}])[0]["rank"], 1)

    def test_size_two(self):
        ranks = [r["rank"] for r in rank_leaderboard([{"team": "A", "solved": 1, "penalty": 0},
                                                       {"team": "B", "solved": 0, "penalty": 0}])]
        self.assertEqual(ranks, [1, 2])

    # boundary: solved / penalty >= 0
    def test_solved_minus_one_invalid(self):
        with self.assertRaises(ValueError):
            rank_leaderboard([{"team": "A", "solved": -1, "penalty": 0}])

    def test_penalty_minus_one_invalid(self):
        with self.assertRaises(ValueError):
            rank_leaderboard([{"team": "A", "solved": 0, "penalty": -1}])

    # boundary: penalty difference of 0 (tie) and 1 (no tie)
    def test_penalty_difference_zero_ties(self):
        ranks = [r["rank"] for r in rank_leaderboard([{"team": "A", "solved": 1, "penalty": 10},
                                                       {"team": "B", "solved": 1, "penalty": 10}])]
        self.assertEqual(ranks, [1, 1])

    def test_penalty_difference_one_no_tie(self):
        ranks = [r["rank"] for r in rank_leaderboard([{"team": "A", "solved": 1, "penalty": 10},
                                                       {"team": "B", "solved": 1, "penalty": 11}])]
        self.assertEqual(ranks, [1, 2])


if __name__ == "__main__":
    unittest.main()
