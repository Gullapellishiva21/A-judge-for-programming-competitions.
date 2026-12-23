"""BLACK-BOX TESTING - Random (random-based) testing (Member D, story D7).

Technique: inputs are generated at random from the valid (and sometimes
invalid) input domain, and each result is checked with an ORACLE: a property
taken from the specification that must always hold, e.g. "a score is never
above max_points". The generator uses a fixed SEED so every run uses the same
inputs and any failure can be repeated.

Tool: Python unittest + the standard ``random`` module.
"""

import os
import random
import shutil
import tempfile
import unittest

from judge.storage import REQUIRED_KEYS, empty_state, export_results_csv

SEED = 7095


class TestStorageRandom(unittest.TestCase):
    def setUp(self):
        self.rng = random.Random(SEED)
        self.folder = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.folder, ignore_errors=True)

    def random_state(self):
        state = empty_state()
        for key in REQUIRED_KEYS:
            for i in range(self.rng.randint(0, 4)):
                state[key]["%s%d" % (key[0], i)] = {"n": self.rng.randint(0, 999),
                                                   "flag": self.rng.choice([True, False]),
                                                   "text": self.rng.choice(["a", "é", "x y", ""])}
        return state

    def test_csv_row_count_random(self):
        for run in range(60):
            rows = [{"rank": i + 1, "team": "T%d" % i, "solved": self.rng.randint(0, 5),
                     "penalty": self.rng.randint(0, 900), "points": self.rng.randint(0, 500)}
                    for i in range(self.rng.randint(0, 10))]
            header = self.rng.choice([True, False])
            path = os.path.join(self.folder, "out%d" % (run % 2), "r%d.csv" % run)
            self.assertEqual(export_results_csv(rows, path, header), len(rows))
            with open(path) as handle:
                self.assertEqual(len(handle.read().splitlines()), len(rows) + (1 if header else 0))

    def test_csv_invalid_random(self):
        for _ in range(20):
            with self.assertRaises(ValueError):
                export_results_csv([{"rank": 1}], os.path.join(self.folder, "x.csv"))
            with self.assertRaises(TypeError):
                export_results_csv(self.rng.choice(["rows", 3, None]), os.path.join(self.folder, "x.csv"))
            with self.assertRaises(ValueError):
                export_results_csv([], os.path.join(self.folder, "x.txt"))


if __name__ == "__main__":
    unittest.main()
