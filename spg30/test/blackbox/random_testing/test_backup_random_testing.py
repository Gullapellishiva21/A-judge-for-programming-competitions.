"""BLACK-BOX TESTING - Random (random-based) testing (Member D, story D8).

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

from judge.storage import (REQUIRED_KEYS, StorageError, create_backup, empty_state,
                           restore_backup, save_state)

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

    def test_backup_never_exceeds_max(self):
        data = os.path.join(self.folder, "data.json")
        save_state(self.random_state(), data)
        for run in range(20):
            folder = os.path.join(self.folder, "b%d" % run)
            maximum = self.rng.randint(1, 5)
            count = self.rng.randint(1, 9)
            for stamp in range(count):
                latest = create_backup(data, folder, maximum, "%03d" % stamp)
            # oracle: never more than max backups, and the newest one is always kept
            self.assertEqual(len(os.listdir(folder)), min(count, maximum))
            self.assertTrue(os.path.exists(latest))
            self.assertEqual(restore_backup(latest, data), data)

    def test_backup_invalid_random(self):
        data = os.path.join(self.folder, "data.json")
        save_state(empty_state(), data)
        for _ in range(20):
            with self.assertRaises(ValueError):
                create_backup(data, self.folder, -self.rng.randint(0, 5), "1")
            with self.assertRaises(ValueError):
                create_backup(data, self.folder, 2, self.rng.choice(["a", "1-2", "x_y"]))
            with self.assertRaises(StorageError):
                create_backup(os.path.join(self.folder, "no%d.json" % self.rng.randint(0, 99)),
                              self.folder, 2, "1")
            with self.assertRaises(StorageError):
                restore_backup(os.path.join(self.folder, "missing.json"), data)


if __name__ == "__main__":
    unittest.main()
