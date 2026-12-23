"""BLACK-BOX TESTING - Random (random-based) testing (Member D, story D2).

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

from judge.storage import REQUIRED_KEYS, StorageError, empty_state, load_state, save_state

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

    def test_save_load_round_trip(self):
        for run in range(60):
            state = self.random_state()
            path = os.path.join(self.folder, "sub%d" % (run % 3), "d.json")
            save_state(state, path)
            # oracle: what is loaded equals what was saved
            self.assertEqual(load_state(path), state)

    def test_load_random_garbage(self):
        for run in range(60):
            path = os.path.join(self.folder, "g%d.json" % run)
            garbage = "".join(self.rng.choice("{}[]:,abc") for _ in range(self.rng.randint(1, 15)))
            with open(path, "w") as handle:
                handle.write(garbage)
            # oracle: garbage is always rejected with StorageError, never accepted silently
            with self.assertRaises(StorageError):
                load_state(path)

    def test_load_random_missing_sections(self):
        for run in range(30):
            keep = [k for k in REQUIRED_KEYS if self.rng.random() < 0.5]
            path = os.path.join(self.folder, "m%d.json" % run)
            with open(path, "w") as handle:
                handle.write('{"version": 1, "data": {%s}}' % ", ".join('"%s": {}' % k for k in keep))
            self.assertEqual(sorted(load_state(path)), sorted(REQUIRED_KEYS))


if __name__ == "__main__":
    unittest.main()
