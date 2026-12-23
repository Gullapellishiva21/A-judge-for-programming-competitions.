"""BLACK-BOX TESTING - Category Partition (Member D, story D6).

Technique: for every function we split each input into CATEGORIES, list the
CHOICES of each category from the user-story specification only (not the
code), mark error choices [error] / single choices [single], and build one
TEST FRAME per meaningful combination. Each test method name is the frame.

Tool: Python unittest (run with coverage.py).
"""

import unittest

from judge.scoring import is_visible_on_scoreboard


# ---------------------------------------------------------------------------
# D6 is_visible_on_scoreboard(minute, duration, freeze, role, published)
#   Category role      : staff (admin/judge) | contestant
#   Category published : yes | no
#   Category freeze    : none (0) | some
#   Category minute    : before freeze | inside freeze | outside contest [error]
#   Category inputs    : valid | bad duration [error] | bad freeze [error]
# ---------------------------------------------------------------------------
class TestIsVisibleCP(unittest.TestCase):
    def test_frame1_staff_inside_freeze_visible(self):
        self.assertTrue(is_visible_on_scoreboard(290, 300, 60, "judge", False))

    def test_frame2_contestant_published_visible(self):
        self.assertTrue(is_visible_on_scoreboard(290, 300, 60, "contestant", True))

    def test_frame3_contestant_no_freeze_visible(self):
        self.assertTrue(is_visible_on_scoreboard(290, 300, 0, "contestant", False))

    def test_frame4_contestant_before_freeze_visible(self):
        self.assertTrue(is_visible_on_scoreboard(100, 300, 60, "contestant", False))

    def test_frame5_contestant_inside_freeze_hidden(self):
        self.assertFalse(is_visible_on_scoreboard(250, 300, 60, "contestant", False))

    def test_frame6_minute_outside_contest_error(self):
        with self.assertRaises(ValueError):
            is_visible_on_scoreboard(301, 300, 60, "contestant", False)

    def test_frame7_bad_duration_error(self):
        with self.assertRaises(ValueError):
            is_visible_on_scoreboard(0, 0, 0, "contestant", False)

    def test_frame8_bad_freeze_error(self):
        with self.assertRaises(ValueError):
            is_visible_on_scoreboard(10, 300, 400, "contestant", False)


if __name__ == "__main__":
    unittest.main()
