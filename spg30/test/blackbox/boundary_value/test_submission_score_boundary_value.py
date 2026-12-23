"""BLACK-BOX TESTING - Boundary Value Analysis (Member D, story D3).

Technique: for every numeric or size limit in the specification we test the
value just BELOW the boundary, ON the boundary and just ABOVE it
(off-point / on-point / in-point). Comments name the boundary being tested.

Tool: Python unittest (run with coverage.py).
"""

import unittest

from judge.scoring import calculate_submission_score


class TestScoreBoundaries(unittest.TestCase):
    # boundary: passed_tests in [0, total]
    def test_passed_minus_one_invalid(self):
        with self.assertRaises(ValueError):
            calculate_submission_score("WA", -1, 10, 100)

    def test_passed_zero(self):
        self.assertEqual(calculate_submission_score("WA", 0, 10, 100), 0.0)

    def test_passed_one(self):
        self.assertEqual(calculate_submission_score("WA", 1, 10, 100), 10.0)

    def test_passed_total_minus_one(self):
        self.assertEqual(calculate_submission_score("WA", 9, 10, 100), 90.0)

    def test_passed_equals_total(self):
        self.assertEqual(calculate_submission_score("WA", 10, 10, 100), 100.0)

    def test_passed_total_plus_one_invalid(self):
        with self.assertRaises(ValueError):
            calculate_submission_score("WA", 11, 10, 100)

    # boundary: total_tests > 0
    def test_total_zero_invalid(self):
        with self.assertRaises(ValueError):
            calculate_submission_score("CE", 0, 0, 100)

    def test_total_one(self):
        self.assertEqual(calculate_submission_score("AC", 1, 1, 100), 100.0)

    # boundary: max_points > 0
    def test_points_zero_invalid(self):
        with self.assertRaises(ValueError):
            calculate_submission_score("AC", 1, 1, 0)

    def test_points_one(self):
        self.assertEqual(calculate_submission_score("AC", 1, 1, 1), 1.0)


if __name__ == "__main__":
    unittest.main()
