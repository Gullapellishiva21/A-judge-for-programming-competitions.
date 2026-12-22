"""BLACK-BOX TESTING - Combinatorial (pairwise / all-pairs) testing (Member D, story D5).

Technique: each function's inputs are reduced to a few FACTORS with a few
LEVELS. Instead of testing every combination, each table below is a pairwise
(all-pairs) covering array: every pair of levels of any two factors appears in
at least one row. Each row lists the inputs and the expected result taken
from the specification (an exception class for invalid combinations).

Tool: Python unittest with subTest (one sub-result per table row).
"""

import unittest

from judge.scoring import rank_leaderboard


class TestRankingPairwise(unittest.TestCase):
    """Factors: number of teams {1, 3} x tie type {no tie, solved tie, full tie}."""

    def test_pairwise_table(self):
        table = [
            ([("A", 1, 10)], [("A", 1)]),
            ([("A", 2, 10), ("B", 1, 5), ("C", 0, 0)], [("A", 1), ("B", 2), ("C", 3)]),
            ([("A", 2, 30), ("B", 2, 10), ("C", 1, 0)], [("B", 1), ("A", 2), ("C", 3)]),
            ([("C", 2, 10), ("A", 2, 10), ("B", 0, 0)], [("A", 1), ("C", 1), ("B", 3)]),
        ]
        for teams, expected in table:
            entries = [{"team": t, "solved": s, "penalty": p} for t, s, p in teams]
            with self.subTest(teams=teams):
                self.assertEqual([(r["team"], r["rank"]) for r in rank_leaderboard(entries)],
                                 expected)

    def test_invalid_entries(self):
        for entries in ([{"team": "A"}], [{"team": "A", "solved": 0, "penalty": -5}]):
            with self.subTest(entries=entries):
                with self.assertRaises(ValueError):
                    rank_leaderboard(entries)
        self.assertEqual(rank_leaderboard([]), [])


if __name__ == "__main__":
    unittest.main()
