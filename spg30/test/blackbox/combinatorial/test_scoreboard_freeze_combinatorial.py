"""BLACK-BOX TESTING - Combinatorial (pairwise / all-pairs) testing (Member D, story D6).

Technique: each function's inputs are reduced to a few FACTORS with a few
LEVELS. Instead of testing every combination, each table below is a pairwise
(all-pairs) covering array: every pair of levels of any two factors appears in
at least one row. Each row lists the inputs and the expected result taken
from the specification (an exception class for invalid combinations).

Tool: Python unittest with subTest (one sub-result per table row).
"""

import unittest

from judge.scoring import is_visible_on_scoreboard


class TestVisibilityPairwise(unittest.TestCase):
    """Factors: role {admin, judge, contestant} x published {T, F}
    x freeze {0, 60} x minute {100 = before freeze, 250 = inside freeze}.
    Contest length 300. Rows 1-6 are the all-pairs array, 7-8 are extra checks."""

    TABLE = [
        ("admin", True, 0, 100, True),
        ("admin", False, 60, 250, True),
        ("judge", True, 60, 100, True),
        ("judge", False, 0, 250, True),
        ("contestant", True, 60, 250, True),
        ("contestant", False, 0, 100, True),
        ("contestant", False, 60, 250, False),
        ("contestant", False, 60, 100, True),
    ]

    def test_pairwise_table(self):
        for role, published, freeze, minute, expected in self.TABLE:
            with self.subTest(role=role, published=published, freeze=freeze, minute=minute):
                self.assertEqual(is_visible_on_scoreboard(minute, 300, freeze, role, published),
                                 expected)


if __name__ == "__main__":
    unittest.main()
