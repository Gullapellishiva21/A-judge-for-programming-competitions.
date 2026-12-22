"""WHITE-BOX TESTING - Statement Coverage (Member D, story D5).

Technique: read the code and choose the SMALLEST set of tests that makes every
statement execute at least once. Each test's comment lists which statements
(by the B# decision labels in judge/scoring.py and judge/storage.py) it reaches.
Goal: 100% statement coverage, measured with coverage.py.
"""

import unittest

from judge.scoring import rank_leaderboard


class TestRankStatements(unittest.TestCase):
    def test_all_statements(self):                    # B1 return [], B3 raise, B4 raise, loop body
        self.assertEqual(rank_leaderboard([]), [])
        self.assertRaises(ValueError, rank_leaderboard, [{"team": "A"}])
        self.assertRaises(ValueError, rank_leaderboard, [{"team": "A", "solved": -1, "penalty": 0}])
        ranked = rank_leaderboard([{"team": "A", "solved": 1, "penalty": 3}])
        self.assertEqual(ranked[0]["rank"], 1)


if __name__ == "__main__":
    unittest.main()
