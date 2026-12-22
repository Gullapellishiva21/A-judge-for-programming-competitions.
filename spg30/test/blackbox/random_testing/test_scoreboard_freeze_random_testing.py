"""BLACK-BOX TESTING - Random (random-based) testing (Member D, story D6).

Technique: inputs are generated at random from the valid (and sometimes
invalid) input domain, and each result is checked with an ORACLE: a property
taken from the specification that must always hold, e.g. "a score is never
above max_points". The generator uses a fixed SEED so every run uses the same
inputs and any failure can be repeated.

Tool: Python unittest + the standard ``random`` module.
"""

import random
import unittest

from judge.scoring import is_visible_on_scoreboard

SEED = 7095

RUNS = 300


class TestScoringRandom(unittest.TestCase):
    def setUp(self):
        self.rng = random.Random(SEED)

    def test_visibility_properties(self):
        for _ in range(RUNS):
            duration = self.rng.randint(1, 600)
            freeze = self.rng.randint(0, duration)
            minute = self.rng.randint(0, duration)
            role = self.rng.choice(["admin", "judge", "contestant"])
            published = self.rng.choice([True, False])
            result = is_visible_on_scoreboard(minute, duration, freeze, role, published)
            # oracle: hidden only for a contestant, unpublished, freeze>0, inside freeze
            hidden = (role == "contestant" and not published and freeze > 0
                      and minute >= duration - freeze)
            self.assertEqual(result, not hidden)

    def test_visibility_invalid_random(self):
        for _ in range(100):
            duration = self.rng.randint(1, 600)
            with self.assertRaises(ValueError):
                is_visible_on_scoreboard(duration + self.rng.randint(1, 9), duration, 0, "admin", False)
            with self.assertRaises(ValueError):
                is_visible_on_scoreboard(0, duration, duration + self.rng.randint(1, 9), "admin", False)
            with self.assertRaises(ValueError):
                is_visible_on_scoreboard(0, -self.rng.randint(0, 9), 0, "admin", False)


if __name__ == "__main__":
    unittest.main()
