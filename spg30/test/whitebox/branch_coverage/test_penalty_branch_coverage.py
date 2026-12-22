"""WHITE-BOX TESTING - Branch (decision) Coverage (Member D, story D4).

Technique: every decision B# in the code must be taken both ways (True and
False) at least once, including loop decisions (loop entered / loop skipped).
Test names give the decision and outcome, e.g. b3_true / b3_false.
Measured with ``coverage run --branch``.
"""

import unittest

from judge.scoring import calculate_penalty


class TestPenaltyBranches(unittest.TestCase):
    def test_b1_true(self):
        self.assertRaises(ValueError, calculate_penalty, ["AC"], 0, 0)

    def test_b1_false_b2_true(self):
        self.assertRaises(ValueError, calculate_penalty, ["AC"], 0, 5, -2)

    def test_b3_loop_not_entered(self):
        self.assertEqual(calculate_penalty([], 0, 5), 0)

    def test_b4_true_b5_true(self):
        self.assertRaises(ValueError, calculate_penalty, ["AC"], -1, 5)

    def test_b4_true_b5_false(self):
        self.assertEqual(calculate_penalty(["AC"], 3, 5), 3)

    def test_b4_false_b6_true(self):
        self.assertEqual(calculate_penalty(["RE", "AC"], 3, 5), 23)

    def test_b4_false_b6_false_loop_exits(self):
        self.assertEqual(calculate_penalty(["CE"], 3, 5), 0)


if __name__ == "__main__":
    unittest.main()
