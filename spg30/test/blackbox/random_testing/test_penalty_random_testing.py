"""BLACK-BOX TESTING - Random (random-based) testing (Member D, story D4).

Technique: inputs are generated at random from the valid (and sometimes
invalid) input domain, and each result is checked with an ORACLE: a property
taken from the specification that must always hold, e.g. "a score is never
above max_points". The generator uses a fixed SEED so every run uses the same
inputs and any failure can be repeated.

Tool: Python unittest + the standard ``random`` module.
"""

import random
import unittest

from judge.scoring import VALID_VERDICTS, calculate_penalty

SEED = 7095

RUNS = 300


class TestScoringRandom(unittest.TestCase):
    def setUp(self):
        self.rng = random.Random(SEED)

    def test_penalty_properties(self):
        for _ in range(RUNS):
            duration = self.rng.randint(1, 600)
            verdicts = [self.rng.choice(VALID_VERDICTS) for _ in range(self.rng.randint(0, 8))]
            minute = self.rng.randint(0, duration)
            per_wrong = self.rng.randint(0, 30)
            result = calculate_penalty(verdicts, minute, duration, per_wrong)
            # oracle: unsolved -> 0, solved -> minute + per_wrong * non-CE attempts before AC
            if "AC" not in verdicts:
                self.assertEqual(result, 0)
            else:
                before = verdicts[:verdicts.index("AC")]
                wrong = len([v for v in before if v != "CE"])
                self.assertEqual(result, minute + per_wrong * wrong)

    def test_penalty_invalid_random(self):
        for _ in range(100):
            duration = self.rng.randint(1, 600)
            with self.assertRaises(ValueError):
                calculate_penalty(["AC"], duration + self.rng.randint(1, 50), duration)
            with self.assertRaises(ValueError):
                calculate_penalty(["AC"], 0, -self.rng.randint(0, 50))
            with self.assertRaises(ValueError):
                calculate_penalty(["AC"], 0, duration, -self.rng.randint(1, 9))


if __name__ == "__main__":
    unittest.main()
