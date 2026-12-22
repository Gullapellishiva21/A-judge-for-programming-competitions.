"""BLACK-BOX TESTING - Combinatorial (pairwise / all-pairs) testing (Member D, story D9).

Technique: each function's inputs are reduced to a few FACTORS with a few
LEVELS. Instead of testing every combination, each table below is a pairwise
(all-pairs) covering array: every pair of levels of any two factors appears in
at least one row. Each row lists the inputs and the expected result taken
from the specification (an exception class for invalid combinations).

Tool: Python unittest with subTest (one sub-result per table row).
"""

import unittest

from judge.scoring import classify_problem_difficulty


class TestDifficultyPairwise(unittest.TestCase):
    """Factors: total teams {4, 10} x solving band {none tried, tried-unsolved,
    low, middle, high}."""

    TABLE = [
        (0, 0, 0, 4, "Unattempted"), (0, 3, 0, 4, "Unsolved"), (1, 6, 1, 4, "Hard"),
        (2, 6, 2, 4, "Medium"), (3, 6, 3, 4, "Easy"),
        (0, 0, 0, 10, "Unattempted"), (0, 5, 0, 10, "Unsolved"), (3, 9, 3, 10, "Hard"),
        (5, 9, 5, 10, "Medium"), (8, 9, 8, 10, "Easy"),
    ]

    def test_pairwise_table(self):
        for accepted, attempts, solved, teams, expected in self.TABLE:
            with self.subTest(accepted=accepted, attempts=attempts, solved=solved, teams=teams):
                self.assertEqual(classify_problem_difficulty(accepted, attempts, solved, teams),
                                 expected)

    def test_invalid_combinations(self):
        for args in [(0, 0, 0, 0), (-1, 0, 0, 4), (3, 2, 0, 4), (1, 3, 2, 4), (5, 5, 5, 4)]:
            with self.subTest(args=args):
                with self.assertRaises(ValueError):
                    classify_problem_difficulty(*args)


if __name__ == "__main__":
    unittest.main()
