"""WHITE-BOX TESTING - Branch (decision) Coverage (Member D, story D9).

Technique: every decision B# in the code must be taken both ways (True and
False) at least once, including loop decisions (loop entered / loop skipped).
Test names give the decision and outcome, e.g. b3_true / b3_false.
Measured with ``coverage run --branch``.
"""

import unittest

from judge.scoring import classify_problem_difficulty


class TestDifficultyBranches(unittest.TestCase):
    def test_b1_true(self):
        self.assertRaises(ValueError, classify_problem_difficulty, 0, 0, 0, 0)

    def test_b2_true(self):
        self.assertRaises(ValueError, classify_problem_difficulty, 0, 0, -1, 3)

    def test_b3_true(self):
        self.assertRaises(ValueError, classify_problem_difficulty, 3, 2, 0, 3)

    def test_b4_true(self):
        self.assertRaises(ValueError, classify_problem_difficulty, 2, 2, 4, 3)

    def test_b5_true(self):
        self.assertEqual(classify_problem_difficulty(0, 0, 0, 3), "Unattempted")

    def test_b6_true(self):
        self.assertEqual(classify_problem_difficulty(3, 3, 3, 3), "Easy")

    def test_b7_true(self):
        self.assertEqual(classify_problem_difficulty(2, 3, 2, 5), "Medium")

    def test_b8_true(self):
        self.assertEqual(classify_problem_difficulty(1, 3, 1, 5), "Hard")

    def test_b8_false(self):
        self.assertEqual(classify_problem_difficulty(0, 3, 0, 5), "Unsolved")


if __name__ == "__main__":
    unittest.main()
