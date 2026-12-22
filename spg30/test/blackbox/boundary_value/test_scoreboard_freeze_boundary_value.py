"""BLACK-BOX TESTING - Boundary Value Analysis (Member D, story D6).

Technique: for every numeric or size limit in the specification we test the
value just BELOW the boundary, ON the boundary and just ABOVE it
(off-point / on-point / in-point). Comments name the boundary being tested.

Tool: Python unittest (run with coverage.py).
"""

import unittest

from judge.scoring import is_visible_on_scoreboard


class TestFreezeBoundaries(unittest.TestCase):
    # contest 300 minutes, freeze 60 -> freeze starts at minute 240
    def test_minute_239_visible(self):
        self.assertTrue(is_visible_on_scoreboard(239, 300, 60, "contestant", False))

    def test_minute_240_hidden(self):
        self.assertFalse(is_visible_on_scoreboard(240, 300, 60, "contestant", False))

    def test_minute_241_hidden(self):
        self.assertFalse(is_visible_on_scoreboard(241, 300, 60, "contestant", False))

    def test_minute_0(self):
        self.assertTrue(is_visible_on_scoreboard(0, 300, 60, "contestant", False))

    def test_minute_300_hidden(self):
        self.assertFalse(is_visible_on_scoreboard(300, 300, 60, "contestant", False))

    def test_minute_minus_one_invalid(self):
        with self.assertRaises(ValueError):
            is_visible_on_scoreboard(-1, 300, 60, "contestant", False)

    def test_minute_301_invalid(self):
        with self.assertRaises(ValueError):
            is_visible_on_scoreboard(301, 300, 60, "contestant", False)

    # boundary: freeze in [0, duration]
    def test_freeze_minus_one_invalid(self):
        with self.assertRaises(ValueError):
            is_visible_on_scoreboard(10, 300, -1, "contestant", False)

    def test_freeze_zero_always_visible(self):
        self.assertTrue(is_visible_on_scoreboard(300, 300, 0, "contestant", False))

    def test_freeze_one(self):
        self.assertFalse(is_visible_on_scoreboard(299, 300, 1, "contestant", False))

    def test_freeze_equals_duration(self):
        self.assertFalse(is_visible_on_scoreboard(0, 300, 300, "contestant", False))

    def test_freeze_duration_plus_one_invalid(self):
        with self.assertRaises(ValueError):
            is_visible_on_scoreboard(0, 300, 301, "contestant", False)

    # boundary: duration > 0
    def test_duration_zero_invalid(self):
        with self.assertRaises(ValueError):
            is_visible_on_scoreboard(0, 0, 0, "contestant", False)

    def test_duration_one(self):
        self.assertTrue(is_visible_on_scoreboard(1, 1, 0, "contestant", False))


if __name__ == "__main__":
    unittest.main()
