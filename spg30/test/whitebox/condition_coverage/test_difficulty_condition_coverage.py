"""WHITE-BOX TESTING - Condition Coverage / MC/DC (Member D, story D9).

Technique: Modified Condition/Decision Coverage. Every COMPOUND decision
(one with ``and`` / ``or``) is listed with its atomic conditions c1, c2, ...
For each condition we include a pair of tests where ONLY that condition
changes and the decision outcome changes with it, showing that the condition
independently affects the decision. Python short-circuits, so "-" marks a
condition that is not evaluated.

For an OR of n conditions the MC/DC set is: all False, plus each single one True.
For an AND of 2 conditions the set is: (T,T), (F,-), (T,F).
"""

import unittest

from judge.scoring import classify_problem_difficulty


class TestDifficultyMCDC(unittest.TestCase):
    """B2: c1 = accepted<0 OR c2 = attempts<0 OR c3 = solved<0.
    B4: c1 = solved > teams OR c2 = solved > accepted."""

    def test_b2_all_false(self):
        self.assertEqual(classify_problem_difficulty(0, 0, 0, 1), "Unattempted")

    def test_b2_c1_true(self):
        self.assertRaises(ValueError, classify_problem_difficulty, -1, 0, 0, 1)

    def test_b2_c2_true(self):
        self.assertRaises(ValueError, classify_problem_difficulty, 0, -1, 0, 1)

    def test_b2_c3_true(self):
        self.assertRaises(ValueError, classify_problem_difficulty, 0, 0, -1, 1)

    def test_b4_all_false(self):
        self.assertEqual(classify_problem_difficulty(1, 1, 1, 1), "Easy")

    def test_b4_c1_true(self):
        self.assertRaises(ValueError, classify_problem_difficulty, 3, 3, 2, 1)

    def test_b4_c1_false_c2_true(self):
        self.assertRaises(ValueError, classify_problem_difficulty, 1, 3, 2, 5)

    def test_single_conditions(self):
        self.assertRaises(ValueError, classify_problem_difficulty, 0, 0, 0, 0)   # B1
        self.assertRaises(ValueError, classify_problem_difficulty, 2, 1, 0, 1)   # B3
        self.assertEqual(classify_problem_difficulty(2, 4, 2, 5), "Medium")      # B6 F, B7 T
        self.assertEqual(classify_problem_difficulty(1, 4, 1, 5), "Hard")        # B7 F, B8 T
        self.assertEqual(classify_problem_difficulty(0, 4, 0, 5), "Unsolved")    # B8 F


if __name__ == "__main__":
    unittest.main()
