"""BLACK-BOX TESTING - Boundary Value Analysis (Member D, story D8).

Technique: for every numeric or size limit in the specification we test the
value just BELOW the boundary, ON the boundary and just ABOVE it
(off-point / on-point / in-point). Comments name the boundary being tested.

Tool: Python unittest (run with coverage.py).
"""

import os
import shutil
import tempfile
import unittest

from judge.storage import StorageError, create_backup, empty_state, restore_backup, save_state


class TestStorageBoundaries(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.mkdtemp()
        self.data = os.path.join(self.folder, "data.json")
        save_state(empty_state(), self.data)

    def tearDown(self):
        shutil.rmtree(self.folder, ignore_errors=True)

    # boundary: max_backups >= 1
    def test_max_backups_zero_invalid(self):
        with self.assertRaises(ValueError):
            create_backup(self.data, os.path.join(self.folder, "b"), 0, "1")

    def test_max_backups_one_keeps_one(self):
        folder = os.path.join(self.folder, "b")
        create_backup(self.data, folder, 1, "1")
        create_backup(self.data, folder, 1, "2")
        self.assertEqual(os.listdir(folder), ["judge_backup_2.json"])

    # boundary: number of backups == max (nothing deleted) and max + 1 (one deleted)
    def test_count_equals_max(self):
        folder = os.path.join(self.folder, "b")
        for stamp in ("1", "2", "3"):
            create_backup(self.data, folder, 3, stamp)
        self.assertEqual(len(os.listdir(folder)), 3)

    def test_count_max_plus_one(self):
        folder = os.path.join(self.folder, "b")
        for stamp in ("1", "2", "3", "4"):
            create_backup(self.data, folder, 3, stamp)
        self.assertNotIn("judge_backup_1.json", os.listdir(folder))

    # boundary: empty timestamp
    def test_empty_timestamp_invalid(self):
        with self.assertRaises(ValueError):
            create_backup(self.data, os.path.join(self.folder, "b"), 3, "")

    # boundary: backup source present / absent; restore target present / absent
    def test_backup_source_boundaries(self):
        missing = os.path.join(self.folder, "missing.json")
        self.assertRaises(StorageError, create_backup, missing, self.folder, 1, "1")
        self.assertRaises(StorageError, restore_backup, missing, self.data)

    def test_restore_after_boundary_backup(self):
        folder = os.path.join(self.folder, "b")
        backup = create_backup(self.data, folder, 1, "1")
        self.assertEqual(restore_backup(backup, self.data), self.data)


if __name__ == "__main__":
    unittest.main()
