"""BLACK-BOX TESTING - Combinatorial (pairwise / all-pairs) testing (Member D, story D3).

Technique: each function's inputs are reduced to a few FACTORS with a few
LEVELS. Instead of testing every combination, each table below is a pairwise
(all-pairs) covering array: every pair of levels of any two factors appears in
at least one row. Each row lists the inputs and the expected result taken
from the specification (an exception class for invalid combinations).

Tool: Python unittest with subTest (one sub-result per table row).
"""

import unittest

from judge.scoring import calculate_submission_score


class TestScorePairwise(unittest.TestCase):
    """Factors: verdict {AC, WA, TLE, RE, CE} x passed {0, 2, 4 of 4} x points {1, 100}."""

    TABLE = [
        ("AC", 0, 1, ValueError), ("AC", 2, 100, ValueError), ("AC", 4, 1, 1.0),
        ("AC", 4, 100, 100.0),
        ("WA", 0, 100, 0.0), ("WA", 2, 1, 0.5), ("WA", 4, 100, 100.0),
        ("TLE", 0, 1, 0.0), ("TLE", 2, 100, 50.0), ("TLE", 4, 1, 1.0),
        ("RE", 0, 100, 0.0), ("RE", 2, 1, 0.5), ("RE", 4, 100, 100.0),
        ("CE", 0, 1, 0.0), ("CE", 2, 100, 0.0), ("CE", 4, 1, 0.0),
    ]

    def test_pairwise_table(self):
        for verdict, passed, points, expected in self.TABLE:
            with self.subTest(verdict=verdict, passed=passed, points=points):
                if expected is ValueError:
                    with self.assertRaises(ValueError):
                        calculate_submission_score(verdict, passed, 4, points)
                else:
                    self.assertEqual(calculate_submission_score(verdict, passed, 4, points), expected)


if __name__ == "__main__":
    unittest.main()
