"""WHITE-BOX TESTING - Condition Coverage / MC/DC (Member D, story D6).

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

from judge.scoring import is_visible_on_scoreboard


class TestVisibilityMCDC(unittest.TestCase):
    """B2: c1 = freeze < 0 OR c2 = freeze > duration.
    B3: c1 = minute < 0 OR c2 = minute > duration."""

    def test_b2_all_false(self):
        self.assertTrue(is_visible_on_scoreboard(0, 10, 10, "admin", False))

    def test_b2_c1_true(self):
        self.assertRaises(ValueError, is_visible_on_scoreboard, 0, 10, -1, "admin", False)

    def test_b2_c2_true(self):
        self.assertRaises(ValueError, is_visible_on_scoreboard, 0, 10, 11, "admin", False)

    def test_b3_all_false(self):
        self.assertTrue(is_visible_on_scoreboard(10, 10, 0, "contestant", False))

    def test_b3_c1_true(self):
        self.assertRaises(ValueError, is_visible_on_scoreboard, -1, 10, 0, "admin", False)

    def test_b3_c2_true(self):
        self.assertRaises(ValueError, is_visible_on_scoreboard, 11, 10, 0, "admin", False)

    def test_single_conditions(self):
        self.assertRaises(ValueError, is_visible_on_scoreboard, 0, 0, 0, "admin", False)   # B1
        self.assertTrue(is_visible_on_scoreboard(9, 10, 5, "admin", False))                # B4 T
        self.assertTrue(is_visible_on_scoreboard(9, 10, 5, "contestant", True))            # B5 T
        self.assertTrue(is_visible_on_scoreboard(9, 10, 0, "contestant", False))           # B6 T
        self.assertTrue(is_visible_on_scoreboard(4, 10, 5, "contestant", False))           # B7 T
        self.assertFalse(is_visible_on_scoreboard(5, 10, 5, "contestant", False))          # B7 F


if __name__ == "__main__":
    unittest.main()
