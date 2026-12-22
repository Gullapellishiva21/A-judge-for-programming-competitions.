"""BLACK-BOX TESTING - Random (random-based) testing (Member D, story D1).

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

from judge.storage import REQUIRED_KEYS, empty_state, save_state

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

    def test_save_random_invalid(self):
        for run in range(30):
            with self.assertRaises((TypeError, ValueError)):
                choice = self.rng.randint(0, 2)
                if choice == 0:
                    save_state(self.rng.choice([[], "x", 5]), os.path.join(self.folder, "a.json"))
                elif choice == 1:
                    save_state(empty_state(), os.path.join(self.folder, "a" + self.rng.choice([".txt", ".js", ""])))
                else:
                    save_state({"users": {}}, os.path.join(self.folder, "a.json"))


if __name__ == "__main__":
    unittest.main()
