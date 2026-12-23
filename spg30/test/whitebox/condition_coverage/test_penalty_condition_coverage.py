"""WHITE-BOX TESTING - Condition Coverage / MC/DC (Member D, story D4).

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

from judge.scoring import calculate_penalty


class TestPenaltyMCDC(unittest.TestCase):
    """B5: c1 = solve_minute < 0  OR  c2 = solve_minute > duration."""

    def test_c1_F_c2_F_decision_F(self):
        self.assertEqual(calculate_penalty(["AC"], 10, 60), 10)

    def test_c1_T_decision_T(self):
        self.assertRaises(ValueError, calculate_penalty, ["AC"], -1, 60)

    def test_c1_F_c2_T_decision_T(self):
        self.assertRaises(ValueError, calculate_penalty, ["AC"], 61, 60)

    def test_single_conditions(self):
        self.assertRaises(ValueError, calculate_penalty, ["AC"], 1, 0)        # B1 T
        self.assertRaises(ValueError, calculate_penalty, ["AC"], 1, 60, -1)   # B2 T
        self.assertEqual(calculate_penalty(["WA", "CE", "AC"], 1, 60), 21)    # B4 F/T, B6 T/F


if __name__ == "__main__":
    unittest.main()
