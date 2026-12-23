"""BLACK-BOX TESTING - Random (random-based) testing (Member D, story D3).

Technique: inputs are generated at random from the valid (and sometimes
invalid) input domain, and each result is checked with an ORACLE: a property
taken from the specification that must always hold, e.g. "a score is never
above max_points". The generator uses a fixed SEED so every run uses the same
inputs and any failure can be repeated.

Tool: Python unittest + the standard ``random`` module.
"""

import random
import unittest

from judge.scoring import VALID_VERDICTS, calculate_submission_score

SEED = 7095

RUNS = 300


class TestScoringRandom(unittest.TestCase):
    def setUp(self):
        self.rng = random.Random(SEED)

    def test_score_properties(self):
        for _ in range(RUNS):
            total = self.rng.randint(1, 50)
            passed = self.rng.randint(0, total)
            points = self.rng.randint(1, 1000)
            verdict = self.rng.choice(VALID_VERDICTS)
            if verdict == "AC":
                passed = total
            score = calculate_submission_score(verdict, passed, total, points)
            # oracle: 0 <= score <= points; CE -> 0; AC -> full; others proportional
            self.assertTrue(0 <= score <= points)
            if verdict == "CE":
                self.assertEqual(score, 0.0)
            elif verdict == "AC":
                self.assertEqual(score, float(points))
            else:
                # rounded to 2 decimals, so it may differ by at most 0.005
                self.assertAlmostEqual(score, points * passed / total, delta=0.0051)

    def test_score_invalid_random(self):
        for _ in range(100):
            total = self.rng.randint(1, 20)
            with self.assertRaises(ValueError):
                calculate_submission_score("WA", total + self.rng.randint(1, 5), total, 100)
            with self.assertRaises(ValueError):
                calculate_submission_score(self.rng.choice(["ok", "", "ac"]), 0, total, 100)


if __name__ == "__main__":
    unittest.main()
