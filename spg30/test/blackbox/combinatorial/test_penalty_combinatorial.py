"""BLACK-BOX TESTING - Combinatorial (pairwise / all-pairs) testing (Member D, story D4).

Technique: each function's inputs are reduced to a few FACTORS with a few
LEVELS. Instead of testing every combination, each table below is a pairwise
(all-pairs) covering array: every pair of levels of any two factors appears in
at least one row. Each row lists the inputs and the expected result taken
from the specification (an exception class for invalid combinations).

Tool: Python unittest with subTest (one sub-result per table row).
"""

import unittest

from judge.scoring import calculate_penalty


class TestPenaltyPairwise(unittest.TestCase):
    """Factors: attempt pattern {none, AC, WA-AC, CE-AC, WA-WA} x minute {0, 150, 300}
    x penalty per wrong {0, 20}. Contest length 300."""

    TABLE = [
        ([], 0, 20, 0), ([], 150, 0, 0), ([], 300, 20, 0),
        (["AC"], 0, 0, 0), (["AC"], 150, 20, 150), (["AC"], 300, 0, 300),
        (["WA", "AC"], 0, 20, 20), (["WA", "AC"], 150, 0, 150), (["WA", "AC"], 300, 20, 320),
        (["CE", "AC"], 0, 0, 0), (["CE", "AC"], 150, 20, 150), (["CE", "AC"], 300, 0, 300),
        (["WA", "WA"], 0, 20, 0), (["WA", "WA"], 150, 0, 0), (["WA", "WA"], 300, 20, 0),
    ]

    def test_pairwise_table(self):
        for verdicts, minute, per_wrong, expected in self.TABLE:
            with self.subTest(verdicts=verdicts, minute=minute, per_wrong=per_wrong):
                self.assertEqual(calculate_penalty(verdicts, minute, 300, per_wrong), expected)


if __name__ == "__main__":
    unittest.main()
