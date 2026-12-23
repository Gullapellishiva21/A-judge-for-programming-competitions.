"""BLACK-BOX TESTING - Random (random-based) testing (Member D, story D9).

Technique: inputs are generated at random from the valid (and sometimes
invalid) input domain, and each result is checked with an ORACLE: a property
taken from the specification that must always hold, e.g. "a score is never
above max_points". The generator uses a fixed SEED so every run uses the same
inputs and any failure can be repeated.

Tool: Python unittest + the standard ``random`` module.
"""

import random
import unittest

from judge.scoring import classify_problem_difficulty

SEED = 7095

RUNS = 300


class TestScoringRandom(unittest.TestCase):
    def setUp(self):
        self.rng = random.Random(SEED)

    def test_difficulty_properties(self):
        for _ in range(RUNS):
            teams = self.rng.randint(1, 40)
            solved = self.rng.randint(0, teams)
            accepted = solved + self.rng.randint(0, 10)
            attempts = accepted + self.rng.randint(0, 20)
            label = classify_problem_difficulty(accepted, attempts, solved, teams)
            ratio = solved / teams
            # oracle: label follows the thresholds in story D9
            if attempts == 0:
                self.assertEqual(label, "Unattempted")
            elif ratio >= 0.75:
                self.assertEqual(label, "Easy")
            elif ratio >= 0.40:
                self.assertEqual(label, "Medium")
            elif solved > 0:
                self.assertEqual(label, "Hard")
            else:
                self.assertEqual(label, "Unsolved")

    def test_difficulty_invalid_random(self):
        for _ in range(100):
            teams = self.rng.randint(1, 40)
            with self.assertRaises(ValueError):
                classify_problem_difficulty(5, 4, 0, teams)
            with self.assertRaises(ValueError):
                classify_problem_difficulty(0, 0, 0, -self.rng.randint(0, 5))
            with self.assertRaises(ValueError):
                classify_problem_difficulty(teams + 1, teams + 1, teams + 1, teams)
            with self.assertRaises(ValueError):
                classify_problem_difficulty(-1, 0, 0, teams)


if __name__ == "__main__":
    unittest.main()
