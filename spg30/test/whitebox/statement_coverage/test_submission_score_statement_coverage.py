"""WHITE-BOX TESTING - Statement Coverage (Member D, story D3).

Technique: read the code and choose the SMALLEST set of tests that makes every
statement execute at least once. Each test's comment lists which statements
(by the B# decision labels in judge/scoring.py and judge/storage.py) it reaches.
Goal: 100% statement coverage, measured with coverage.py.
"""

import unittest

from judge.scoring import calculate_submission_score


class TestScoreStatements(unittest.TestCase):
    """calculate_submission_score: 7 raise/return statements -> 7 tests."""

    def test_s1_raise_unknown_verdict(self):          # B1 raise
        self.assertRaises(ValueError, calculate_submission_score, "?", 0, 1, 1)

    def test_s2_raise_total(self):                    # B2 raise
        self.assertRaises(ValueError, calculate_submission_score, "WA", 0, 0, 1)

    def test_s3_raise_passed(self):                   # B3 raise
        self.assertRaises(ValueError, calculate_submission_score, "WA", 5, 1, 1)

    def test_s4_raise_points(self):                   # B4 raise
        self.assertRaises(ValueError, calculate_submission_score, "WA", 0, 1, 0)

    def test_s5_return_ce(self):                      # B5 return 0.0
        self.assertEqual(calculate_submission_score("CE", 0, 1, 10), 0.0)

    def test_s6_raise_ac_partial(self):               # B7 raise
        self.assertRaises(ValueError, calculate_submission_score, "AC", 0, 1, 10)

    def test_s7_return_full_and_partial(self):        # B7 return max, final return
        self.assertEqual(calculate_submission_score("AC", 1, 1, 10), 10.0)
        self.assertEqual(calculate_submission_score("WA", 1, 2, 10), 5.0)


if __name__ == "__main__":
    unittest.main()
