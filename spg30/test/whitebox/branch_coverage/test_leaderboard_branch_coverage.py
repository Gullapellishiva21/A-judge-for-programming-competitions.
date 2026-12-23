"""WHITE-BOX TESTING - Branch (decision) Coverage (Member D, story D5).

Technique: every decision B# in the code must be taken both ways (True and
False) at least once, including loop decisions (loop entered / loop skipped).
Test names give the decision and outcome, e.g. b3_true / b3_false.
Measured with ``coverage run --branch``.
"""

import unittest

from judge.scoring import rank_leaderboard


class TestRankBranches(unittest.TestCase):
    def test_b1_true(self):
        self.assertEqual(rank_leaderboard([]), [])

    def test_b3_true(self):
        self.assertRaises(ValueError, rank_leaderboard, [{"solved": 1, "penalty": 1}])

    def test_b3_false_b4_true(self):
        self.assertRaises(ValueError, rank_leaderboard, [{"team": "A", "solved": 0, "penalty": -1}])

    def test_b6_true_and_false(self):
        ranked = rank_leaderboard([{"team": "A", "solved": 1, "penalty": 5},
                                   {"team": "B", "solved": 1, "penalty": 5},   # B6 False (tie)
                                   {"team": "C", "solved": 0, "penalty": 0}])  # B6 True
        self.assertEqual([r["rank"] for r in ranked], [1, 1, 3])


if __name__ == "__main__":
    unittest.main()
