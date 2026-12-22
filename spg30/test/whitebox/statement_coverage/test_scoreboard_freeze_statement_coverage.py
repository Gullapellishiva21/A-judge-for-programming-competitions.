"""WHITE-BOX TESTING - Statement Coverage (Member D, story D6).

Technique: read the code and choose the SMALLEST set of tests that makes every
statement execute at least once. Each test's comment lists which statements
(by the B# decision labels in judge/scoring.py and judge/storage.py) it reaches.
Goal: 100% statement coverage, measured with coverage.py.
"""

import unittest

from judge.scoring import is_visible_on_scoreboard


class TestVisibilityStatements(unittest.TestCase):
    def test_raises(self):                            # B1, B2, B3 raise
        self.assertRaises(ValueError, is_visible_on_scoreboard, 0, 0, 0, "admin", False)
        self.assertRaises(ValueError, is_visible_on_scoreboard, 0, 10, 11, "admin", False)
        self.assertRaises(ValueError, is_visible_on_scoreboard, 11, 10, 0, "admin", False)

    def test_returns(self):                           # B4, B5, B6, B7 True and final False
        self.assertTrue(is_visible_on_scoreboard(9, 10, 5, "admin", False))
        self.assertTrue(is_visible_on_scoreboard(9, 10, 5, "contestant", True))
        self.assertTrue(is_visible_on_scoreboard(9, 10, 0, "contestant", False))
        self.assertTrue(is_visible_on_scoreboard(1, 10, 5, "contestant", False))
        self.assertFalse(is_visible_on_scoreboard(9, 10, 5, "contestant", False))


if __name__ == "__main__":
    unittest.main()
