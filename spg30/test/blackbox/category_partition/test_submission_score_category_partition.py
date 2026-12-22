"""BLACK-BOX TESTING - Category Partition (Member D, story D3).

Technique: for every function we split each input into CATEGORIES, list the
CHOICES of each category from the user-story specification only (not the
code), mark error choices [error] / single choices [single], and build one
TEST FRAME per meaningful combination. Each test method name is the frame.

Tool: Python unittest (run with coverage.py).
"""

import unittest

from judge.scoring import calculate_submission_score


# ---------------------------------------------------------------------------
# D3 calculate_submission_score(verdict, passed, total, max_points)
#   Category verdict : AC | partial verdict (WA/TLE/RE) | CE | unknown [error]
#   Category passed  : none (0) | some | all | negative [error] | > total [error]
#   Category total   : positive | zero or less [error]
#   Category points  : positive | zero or less [error]
# ---------------------------------------------------------------------------
class TestCalculateSubmissionScoreCP(unittest.TestCase):
    def test_frame1_ac_all_passed(self):
        self.assertEqual(calculate_submission_score("AC", 5, 5, 100), 100.0)

    def test_frame2_ac_not_all_passed_error(self):
        with self.assertRaises(ValueError):
            calculate_submission_score("AC", 4, 5, 100)

    def test_frame3_wa_some_passed(self):
        self.assertEqual(calculate_submission_score("WA", 2, 5, 100), 40.0)

    def test_frame4_tle_none_passed(self):
        self.assertEqual(calculate_submission_score("TLE", 0, 4, 100), 0.0)

    def test_frame5_re_some_passed_rounding(self):
        self.assertEqual(calculate_submission_score("RE", 1, 3, 100), 33.33)

    def test_frame6_ce_gives_zero(self):
        self.assertEqual(calculate_submission_score("CE", 0, 3, 100), 0.0)

    def test_frame7_unknown_verdict_error(self):
        with self.assertRaises(ValueError):
            calculate_submission_score("XX", 1, 3, 100)

    def test_frame8_negative_passed_error(self):
        with self.assertRaises(ValueError):
            calculate_submission_score("WA", -1, 3, 100)

    def test_frame9_passed_above_total_error(self):
        with self.assertRaises(ValueError):
            calculate_submission_score("WA", 4, 3, 100)

    def test_frame10_total_not_positive_error(self):
        with self.assertRaises(ValueError):
            calculate_submission_score("WA", 0, 0, 100)

    def test_frame11_points_not_positive_error(self):
        with self.assertRaises(ValueError):
            calculate_submission_score("WA", 1, 3, 0)


if __name__ == "__main__":
    unittest.main()
