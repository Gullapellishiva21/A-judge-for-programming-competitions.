"""BLACK-BOX TESTING - Combinatorial (pairwise / all-pairs) testing (Member D, story D8).

Technique: each function's inputs are reduced to a few FACTORS with a few
LEVELS. Instead of testing every combination, each table below is a pairwise
(all-pairs) covering array: every pair of levels of any two factors appears in
at least one row. Each row lists the inputs and the expected result taken
from the specification (an exception class for invalid combinations).

Tool: Python unittest with subTest (one sub-result per table row).
"""

import os
import shutil
import tempfile
import unittest

from judge.storage import StorageError, create_backup, empty_state, restore_backup, save_state


class TestStoragePairwise(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.folder, ignore_errors=True)

    def path(self, *parts):
        return os.path.join(self.folder, *parts)

    def test_backup_pairwise(self):
        """Factors: max_backups {1, 3} x existing backups {0, 2, 3} x folder {new, exists}."""
        data = self.path("data.json")
        save_state(empty_state(), data)
        table = [(1, 0, 1), (3, 0, 1), (1, 2, 1), (3, 2, 3), (1, 3, 1), (3, 3, 3)]
        for index, (maximum, existing, expected) in enumerate(table):
            folder = self.path("b%d" % index)
            for stamp in range(existing):
                create_backup(data, folder, 10, str(stamp))
            with self.subTest(maximum=maximum, existing=existing):
                latest = create_backup(data, folder, maximum, "99")
                self.assertEqual(len(os.listdir(folder)), expected)
                self.assertEqual(restore_backup(latest, data), data)

    def test_backup_invalid_combinations(self):
        data = self.path("data.json")
        save_state(empty_state(), data)
        for source, maximum, stamp, error in [(self.path("x.json"), 1, "1", StorageError),
                                              (data, 0, "1", ValueError),
                                              (data, 1, "a", ValueError)]:
            with self.subTest(source=source, maximum=maximum, stamp=stamp):
                with self.assertRaises(error):
                    create_backup(source, self.path("b"), maximum, stamp)
        with self.assertRaises(StorageError):
            restore_backup(self.path("nothing.json"), data)


if __name__ == "__main__":
    unittest.main()
