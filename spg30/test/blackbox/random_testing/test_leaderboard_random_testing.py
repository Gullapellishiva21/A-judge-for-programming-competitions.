"""BLACK-BOX TESTING - Random (random-based) testing (Member D, story D5).

Technique: inputs are generated at random from the valid (and sometimes
invalid) input domain, and each result is checked with an ORACLE: a property
taken from the specification that must always hold, e.g. "a score is never
above max_points". The generator uses a fixed SEED so every run uses the same
inputs and any failure can be repeated.

Tool: Python unittest + the standard ``random`` module.
"""

import random
import unittest

from judge.scoring import rank_leaderboard

SEED = 7095

RUNS = 300


class TestScoringRandom(unittest.TestCase):
    def setUp(self):
        self.rng = random.Random(SEED)

    def test_ranking_properties(self):
        for _ in range(RUNS):
            entries = [{"team": "T%02d" % i, "solved": self.rng.randint(0, 5),
                        "penalty": self.rng.randint(0, 50)}
                       for i in range(self.rng.randint(0, 12))]
            ranked = rank_leaderboard(entries)
            # oracle 1: same teams, same length
            self.assertEqual(sorted(r["team"] for r in ranked), sorted(e["team"] for e in entries))
            for i in range(1, len(ranked)):
                prev, cur = ranked[i - 1], ranked[i]
                # oracle 2: order is solved desc, then penalty asc
                self.assertTrue((prev["solved"], -prev["penalty"]) >= (cur["solved"], -cur["penalty"]))
                # oracle 3: equal score -> equal rank, otherwise rank = position
                if (prev["solved"], prev["penalty"]) == (cur["solved"], cur["penalty"]):
                    self.assertEqual(prev["rank"], cur["rank"])
                else:
                    self.assertEqual(cur["rank"], i + 1)
            if ranked:
                self.assertEqual(ranked[0]["rank"], 1)

    def test_ranking_invalid_random(self):
        for _ in range(50):
            with self.assertRaises(ValueError):
                rank_leaderboard([{"team": "A", "solved": -self.rng.randint(1, 9), "penalty": 0}])
            with self.assertRaises(ValueError):
                rank_leaderboard([{"team": "A", "penalty": 0}])


if __name__ == "__main__":
    unittest.main()
