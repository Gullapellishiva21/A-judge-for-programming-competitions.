"""WHITE-BOX TESTING - Statement Coverage (Member D, story D4).

Technique: read the code and choose the SMALLEST set of tests that makes every
statement execute at least once. Each test's comment lists which statements
(by the B# decision labels in judge/scoring.py and judge/storage.py) it reaches.
Goal: 100% statement coverage, measured with coverage.py.
"""

import unittest

from judge.scoring import calculate_penalty


class TestPenaltyStatements(unittest.TestCase):
    def test_raises(self):                            # B1 raise, B2 raise, B5 raise
        self.assertRaises(ValueError, calculate_penalty, [], 0, 0)
        self.assertRaises(ValueError, calculate_penalty, [], 0, 10, -1)
        self.assertRaises(ValueError, calculate_penalty, ["AC"], 11, 10)

    def test_wrong_then_ac_and_unsolved(self):        # wrong_attempts += 1, return penalty, return 0
        self.assertEqual(calculate_penalty(["WA", "AC"], 5, 10), 25)
        self.assertEqual(calculate_penalty(["CE"], 5, 10), 0)


if __name__ == "__main__":
    unittest.main()
