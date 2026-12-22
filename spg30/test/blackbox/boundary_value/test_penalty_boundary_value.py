"""BLACK-BOX TESTING - Boundary Value Analysis (Member D, story D4).

Technique: for every numeric or size limit in the specification we test the
value just BELOW the boundary, ON the boundary and just ABOVE it
(off-point / on-point / in-point). Comments name the boundary being tested.

Tool: Python unittest (run with coverage.py).
"""

import unittest

from judge.scoring import calculate_penalty


class TestPenaltyBoundaries(unittest.TestCase):
    # boundary: solve_minute in [0, duration]
    def test_minute_minus_one_invalid(self):
        with self.assertRaises(ValueError):
            calculate_penalty(["AC"], -1, 300)

    def test_minute_zero(self):
        self.assertEqual(calculate_penalty(["AC"], 0, 300), 0)

    def test_minute_duration(self):
        self.assertEqual(calculate_penalty(["AC"], 300, 300), 300)

    def test_minute_duration_plus_one_invalid(self):
        with self.assertRaises(ValueError):
            calculate_penalty(["AC"], 301, 300)

    # boundary: duration > 0
    def test_duration_zero_invalid(self):
        with self.assertRaises(ValueError):
            calculate_penalty([], 0, 0)

    def test_duration_one(self):
        self.assertEqual(calculate_penalty(["AC"], 1, 1), 1)

    # boundary: penalty_per_wrong >= 0
    def test_penalty_minus_one_invalid(self):
        with self.assertRaises(ValueError):
            calculate_penalty(["WA", "AC"], 10, 300, -1)

    def test_penalty_zero(self):
        self.assertEqual(calculate_penalty(["WA", "AC"], 10, 300, 0), 10)

    # boundary: number of wrong attempts 0 / 1
    def test_zero_wrong_attempts(self):
        self.assertEqual(calculate_penalty(["AC"], 10, 300), 10)

    def test_one_wrong_attempt(self):
        self.assertEqual(calculate_penalty(["WA", "AC"], 10, 300), 30)


if __name__ == "__main__":
    unittest.main()
