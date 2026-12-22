"""BLACK-BOX TESTING - Boundary Value Analysis (Member D, story D9).

Technique: for every numeric or size limit in the specification we test the
value just BELOW the boundary, ON the boundary and just ABOVE it
(off-point / on-point / in-point). Comments name the boundary being tested.

Tool: Python unittest (run with coverage.py).
"""

import unittest

from judge.scoring import classify_problem_difficulty


class TestDifficultyBoundaries(unittest.TestCase):
    # 20 teams: 15 solved = 75% (Easy), 14 = 70% (Medium)
    def test_ratio_75_percent_easy(self):
        self.assertEqual(classify_problem_difficulty(15, 30, 15, 20), "Easy")

    def test_ratio_just_below_75_medium(self):
        self.assertEqual(classify_problem_difficulty(14, 30, 14, 20), "Medium")

    # 20 teams: 8 solved = 40% (Medium), 7 = 35% (Hard)
    def test_ratio_40_percent_medium(self):
        self.assertEqual(classify_problem_difficulty(8, 30, 8, 20), "Medium")

    def test_ratio_just_below_40_hard(self):
        self.assertEqual(classify_problem_difficulty(7, 30, 7, 20), "Hard")

    # solved teams 0 / 1
    def test_one_solver_hard(self):
        self.assertEqual(classify_problem_difficulty(1, 30, 1, 20), "Hard")

    def test_zero_solvers_unsolved(self):
        self.assertEqual(classify_problem_difficulty(0, 30, 0, 20), "Unsolved")

    # attempts 0 / 1
    def test_attempts_zero(self):
        self.assertEqual(classify_problem_difficulty(0, 0, 0, 20), "Unattempted")

    def test_attempts_one(self):
        self.assertEqual(classify_problem_difficulty(0, 1, 0, 20), "Unsolved")

    # total_teams > 0 ; accepted <= attempts ; solved <= teams
    def test_teams_zero_invalid(self):
        with self.assertRaises(ValueError):
            classify_problem_difficulty(0, 0, 0, 0)

    def test_teams_one(self):
        self.assertEqual(classify_problem_difficulty(1, 1, 1, 1), "Easy")

    def test_accepted_equals_attempts(self):
        self.assertEqual(classify_problem_difficulty(5, 5, 5, 5), "Easy")

    def test_accepted_attempts_plus_one_invalid(self):
        with self.assertRaises(ValueError):
            classify_problem_difficulty(6, 5, 5, 10)

    def test_solved_teams_plus_one_invalid(self):
        with self.assertRaises(ValueError):
            classify_problem_difficulty(6, 6, 6, 5)

    def test_negative_count_invalid(self):
        with self.assertRaises(ValueError):
            classify_problem_difficulty(0, -1, 0, 5)


if __name__ == "__main__":
    unittest.main()
