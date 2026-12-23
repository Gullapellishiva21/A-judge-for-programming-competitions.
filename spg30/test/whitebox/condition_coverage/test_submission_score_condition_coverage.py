"""WHITE-BOX TESTING - Condition Coverage / MC/DC (Member D, story D3).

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

from judge.scoring import calculate_submission_score


class TestScoreMCDC(unittest.TestCase):
    """B3: c1 = passed < 0  OR  c2 = passed > total."""

    def test_c1_F_c2_F_decision_F(self):
        self.assertEqual(calculate_submission_score("WA", 1, 2, 10), 5.0)

    def test_c1_T_decision_T(self):
        self.assertRaises(ValueError, calculate_submission_score, "WA", -1, 2, 10)

    def test_c1_F_c2_T_decision_T(self):
        self.assertRaises(ValueError, calculate_submission_score, "WA", 3, 2, 10)

    def test_simple_decisions_both_ways(self):
        # B1, B2, B4, B5, B6, B7 are single conditions: True and False each
        self.assertRaises(ValueError, calculate_submission_score, "??", 1, 2, 10)
        self.assertRaises(ValueError, calculate_submission_score, "WA", 1, 0, 10)
        self.assertRaises(ValueError, calculate_submission_score, "WA", 1, 2, 0)
        self.assertEqual(calculate_submission_score("CE", 1, 2, 10), 0.0)
        self.assertRaises(ValueError, calculate_submission_score, "AC", 1, 2, 10)
        self.assertEqual(calculate_submission_score("AC", 2, 2, 10), 10.0)


if __name__ == "__main__":
    unittest.main()
