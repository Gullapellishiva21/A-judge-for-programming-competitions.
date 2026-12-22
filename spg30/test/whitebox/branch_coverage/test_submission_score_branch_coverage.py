"""WHITE-BOX TESTING - Branch (decision) Coverage (Member D, story D3).

Technique: every decision B# in the code must be taken both ways (True and
False) at least once, including loop decisions (loop entered / loop skipped).
Test names give the decision and outcome, e.g. b3_true / b3_false.
Measured with ``coverage run --branch``.
"""

import unittest

from judge.scoring import calculate_submission_score


class TestScoreBranches(unittest.TestCase):
    def test_b1_true(self):
        self.assertRaises(ValueError, calculate_submission_score, "BAD", 0, 1, 1)

    def test_b1_false_b2_true(self):
        self.assertRaises(ValueError, calculate_submission_score, "WA", 0, -1, 1)

    def test_b2_false_b3_true(self):
        self.assertRaises(ValueError, calculate_submission_score, "WA", -1, 1, 1)

    def test_b3_false_b4_true(self):
        self.assertRaises(ValueError, calculate_submission_score, "WA", 1, 1, -5)

    def test_b4_false_b5_true(self):
        self.assertEqual(calculate_submission_score("CE", 1, 1, 5), 0.0)

    def test_b5_false_b6_true_b7_true(self):
        self.assertRaises(ValueError, calculate_submission_score, "AC", 1, 2, 5)

    def test_b6_true_b7_false(self):
        self.assertEqual(calculate_submission_score("AC", 2, 2, 5), 5.0)

    def test_b6_false(self):
        self.assertEqual(calculate_submission_score("TLE", 1, 2, 5), 2.5)


if __name__ == "__main__":
    unittest.main()
