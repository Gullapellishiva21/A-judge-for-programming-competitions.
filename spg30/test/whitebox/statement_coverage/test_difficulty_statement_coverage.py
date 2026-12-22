"""WHITE-BOX TESTING - Statement Coverage (Member D, story D9).

Technique: read the code and choose the SMALLEST set of tests that makes every
statement execute at least once. Each test's comment lists which statements
(by the B# decision labels in judge/scoring.py and judge/storage.py) it reaches.
Goal: 100% statement coverage, measured with coverage.py.
"""

import unittest

from judge.scoring import classify_problem_difficulty


class TestDifficultyStatements(unittest.TestCase):
    def test_raises(self):                            # B1..B4 raise
        for args in [(0, 0, 0, 0), (-1, 0, 0, 1), (2, 1, 0, 1), (1, 1, 2, 1)]:
            self.assertRaises(ValueError, classify_problem_difficulty, *args)

    def test_returns(self):                           # B5..B8 returns and final return
        self.assertEqual(classify_problem_difficulty(0, 0, 0, 4), "Unattempted")
        self.assertEqual(classify_problem_difficulty(4, 4, 4, 4), "Easy")
        self.assertEqual(classify_problem_difficulty(2, 4, 2, 4), "Medium")
        self.assertEqual(classify_problem_difficulty(1, 4, 1, 4), "Hard")
        self.assertEqual(classify_problem_difficulty(0, 4, 0, 4), "Unsolved")


if __name__ == "__main__":
    unittest.main()
