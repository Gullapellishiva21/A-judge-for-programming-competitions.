"""WHITE-BOX TESTING - Branch (decision) Coverage (Member D, story D6).

Technique: every decision B# in the code must be taken both ways (True and
False) at least once, including loop decisions (loop entered / loop skipped).
Test names give the decision and outcome, e.g. b3_true / b3_false.
Measured with ``coverage run --branch``.
"""

import unittest

from judge.scoring import is_visible_on_scoreboard


class TestVisibilityBranches(unittest.TestCase):
    def test_b1_true(self):
        self.assertRaises(ValueError, is_visible_on_scoreboard, 0, -1, 0, "judge", False)

    def test_b2_true(self):
        self.assertRaises(ValueError, is_visible_on_scoreboard, 0, 10, -1, "judge", False)

    def test_b3_true(self):
        self.assertRaises(ValueError, is_visible_on_scoreboard, -1, 10, 0, "judge", False)

    def test_b4_true(self):
        self.assertTrue(is_visible_on_scoreboard(9, 10, 5, "judge", False))

    def test_b4_false_b5_true(self):
        self.assertTrue(is_visible_on_scoreboard(9, 10, 5, "contestant", True))

    def test_b5_false_b6_true(self):
        self.assertTrue(is_visible_on_scoreboard(9, 10, 0, "contestant", False))

    def test_b6_false_b7_true(self):
        self.assertTrue(is_visible_on_scoreboard(4, 10, 5, "contestant", False))

    def test_b7_false(self):
        self.assertFalse(is_visible_on_scoreboard(5, 10, 5, "contestant", False))


if __name__ == "__main__":
    unittest.main()
