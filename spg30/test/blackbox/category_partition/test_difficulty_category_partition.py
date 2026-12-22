"""BLACK-BOX TESTING - Category Partition (Member D, story D9).

Technique: for every function we split each input into CATEGORIES, list the
CHOICES of each category from the user-story specification only (not the
code), mark error choices [error] / single choices [single], and build one
TEST FRAME per meaningful combination. Each test method name is the frame.

Tool: Python unittest (run with coverage.py).
"""

import unittest

from judge.scoring import classify_problem_difficulty


# ---------------------------------------------------------------------------
# D9 classify_problem_difficulty(accepted, attempts, solved_teams, teams)
#   Category attempts : zero | some
#   Category ratio    : >=75% | 40-75% | <40% but >0 | 0
#   Category validity : valid | teams<=0 | negative | accepted>attempts | solved inconsistent [error]
# ---------------------------------------------------------------------------
class TestClassifyDifficultyCP(unittest.TestCase):
    def test_frame1_unattempted(self):
        self.assertEqual(classify_problem_difficulty(0, 0, 0, 10), "Unattempted")

    def test_frame2_easy(self):
        self.assertEqual(classify_problem_difficulty(9, 12, 8, 10), "Easy")

    def test_frame3_medium(self):
        self.assertEqual(classify_problem_difficulty(5, 20, 5, 10), "Medium")

    def test_frame4_hard(self):
        self.assertEqual(classify_problem_difficulty(2, 30, 2, 10), "Hard")

    def test_frame5_unsolved(self):
        self.assertEqual(classify_problem_difficulty(0, 15, 0, 10), "Unsolved")

    def test_frame6_no_teams_error(self):
        with self.assertRaises(ValueError):
            classify_problem_difficulty(0, 0, 0, 0)

    def test_frame7_negative_error(self):
        with self.assertRaises(ValueError):
            classify_problem_difficulty(-1, 5, 0, 10)

    def test_frame8_accepted_above_attempts_error(self):
        with self.assertRaises(ValueError):
            classify_problem_difficulty(6, 5, 1, 10)

    def test_frame9_solved_inconsistent_error(self):
        with self.assertRaises(ValueError):
            classify_problem_difficulty(1, 5, 3, 10)


if __name__ == "__main__":
    unittest.main()
