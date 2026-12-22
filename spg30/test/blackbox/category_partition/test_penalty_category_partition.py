"""BLACK-BOX TESTING - Category Partition (Member D, story D4).

Technique: for every function we split each input into CATEGORIES, list the
CHOICES of each category from the user-story specification only (not the
code), mark error choices [error] / single choices [single], and build one
TEST FRAME per meaningful combination. Each test method name is the frame.

Tool: Python unittest (run with coverage.py).
"""

import unittest

from judge.scoring import calculate_penalty


# ---------------------------------------------------------------------------
# D4 calculate_penalty(verdicts, solve_minute, duration, penalty_per_wrong)
#   Category verdicts : empty | no AC | AC first | wrong tries then AC | CE then AC
#   Category minute   : inside contest | outside contest [error]
#   Category duration : positive | zero or less [error]
#   Category penalty  : default 20 | custom | negative [error]
# ---------------------------------------------------------------------------
class TestCalculatePenaltyCP(unittest.TestCase):
    def test_frame1_empty_list_unsolved(self):
        self.assertEqual(calculate_penalty([], 50, 300), 0)

    def test_frame2_no_ac_unsolved(self):
        self.assertEqual(calculate_penalty(["WA", "TLE", "RE"], 50, 300), 0)

    def test_frame3_ac_first_try(self):
        self.assertEqual(calculate_penalty(["AC"], 37, 300), 37)

    def test_frame4_two_wrong_then_ac(self):
        self.assertEqual(calculate_penalty(["WA", "RE", "AC"], 60, 300), 100)

    def test_frame5_compile_error_not_counted(self):
        self.assertEqual(calculate_penalty(["CE", "CE", "AC"], 10, 300), 10)

    def test_frame6_custom_penalty(self):
        self.assertEqual(calculate_penalty(["WA", "AC"], 10, 300, penalty_per_wrong=5), 15)

    def test_frame7_attempts_after_ac_ignored(self):
        self.assertEqual(calculate_penalty(["AC", "WA", "WA"], 5, 300), 5)

    def test_frame8_minute_outside_contest_error(self):
        with self.assertRaises(ValueError):
            calculate_penalty(["AC"], 301, 300)

    def test_frame9_duration_not_positive_error(self):
        with self.assertRaises(ValueError):
            calculate_penalty(["AC"], 0, 0)

    def test_frame10_negative_penalty_error(self):
        with self.assertRaises(ValueError):
            calculate_penalty(["AC"], 5, 300, penalty_per_wrong=-1)


if __name__ == "__main__":
    unittest.main()
