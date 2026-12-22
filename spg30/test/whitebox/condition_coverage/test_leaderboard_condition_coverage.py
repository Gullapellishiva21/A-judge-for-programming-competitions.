"""WHITE-BOX TESTING - Condition Coverage / MC/DC (Member D, story D5).

Technique: Modified Condition/Decision Coverage. Every COMPOUND decision
(one with ``and`` / ``or``) is listed with its atomic conditions c1, c2, ...
For each condition we include a pair of tests where ONLY that condition
changes and the decision outcome changes with it, showing that the condition
independently affects the decision. Python short-circuits, so "-" marks a
condition that is not evaluated.

For an OR of n conditions the MC/DC set is: all False, plus each single one True.
For an AND of 2 conditions the set is: (T,T), (F,-), (T,F).
"""

import unittest

from judge.scoring import rank_leaderboard


class TestRankMCDC(unittest.TestCase):
    """B3: c1 = 'team' missing OR c2 = 'solved' missing OR c3 = 'penalty' missing.
    B4: c1 = solved < 0 OR c2 = penalty < 0."""

    def test_b3_all_false(self):
        self.assertEqual(rank_leaderboard([{"team": "A", "solved": 0, "penalty": 0}])[0]["rank"], 1)

    def test_b3_c1_true(self):
        self.assertRaises(ValueError, rank_leaderboard, [{"solved": 0, "penalty": 0}])

    def test_b3_c2_true(self):
        self.assertRaises(ValueError, rank_leaderboard, [{"team": "A", "penalty": 0}])

    def test_b3_c3_true(self):
        self.assertRaises(ValueError, rank_leaderboard, [{"team": "A", "solved": 0}])

    def test_b4_c1_true(self):
        self.assertRaises(ValueError, rank_leaderboard, [{"team": "A", "solved": -1, "penalty": 0}])

    def test_b4_c1_false_c2_true(self):
        self.assertRaises(ValueError, rank_leaderboard, [{"team": "A", "solved": 0, "penalty": -1}])

    def test_b1_and_b6(self):
        self.assertEqual(rank_leaderboard([]), [])
        ranks = [r["rank"] for r in rank_leaderboard([{"team": "A", "solved": 1, "penalty": 1},
                                                       {"team": "B", "solved": 1, "penalty": 1},
                                                       {"team": "C", "solved": 1, "penalty": 2}])]
        self.assertEqual(ranks, [1, 1, 3])


if __name__ == "__main__":
    unittest.main()
