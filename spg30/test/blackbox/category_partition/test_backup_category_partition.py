"""BLACK-BOX TESTING - Category Partition (Member D, story D8).

Technique: for every function we split each input into CATEGORIES, list the
CHOICES of each category from the user-story specification only (not the
code), mark error choices [error] / single choices [single], and build one
TEST FRAME per meaningful combination. Each test method name is the frame.

Tool: Python unittest (run with coverage.py).
"""

import os
import shutil
import tempfile
import unittest

from judge.storage import (StorageError, create_backup, empty_state, load_state,
                           restore_backup, save_state)


class TempDirTestCase(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.folder, ignore_errors=True)

    def path(self, *parts):
        return os.path.join(self.folder, *parts)


# ---------------------------------------------------------------------------
# D8 create_backup / restore_backup
#   source: exists | missing [error];  max: >=1 | <1 [error]
#   timestamp: digits/underscores | other [error];  folder: exists | created
#   count after backup: <= max | > max (oldest deleted)
#   restore: valid backup | missing [error] | corrupt [error]
# ---------------------------------------------------------------------------
class TestBackupCP(TempDirTestCase):
    def setUp(self):
        super().setUp()
        self.data = self.path("data.json")
        save_state(empty_state(), self.data)
        self.backups = self.path("backups")

    def test_frame1_first_backup_creates_folder(self):
        path = create_backup(self.data, self.backups, 3, "20261212_1000")
        self.assertTrue(os.path.exists(path))

    def test_frame2_rotation_keeps_newest(self):
        for stamp in ("1", "2", "3", "4"):
            create_backup(self.data, self.backups, 2, stamp)
        self.assertEqual(sorted(os.listdir(self.backups)),
                         ["judge_backup_3.json", "judge_backup_4.json"])

    def test_frame3_missing_source_error(self):
        with self.assertRaises(StorageError):
            create_backup(self.path("none.json"), self.backups, 3, "1")

    def test_frame4_bad_max_error(self):
        with self.assertRaises(ValueError):
            create_backup(self.data, self.backups, 0, "1")

    def test_frame5_bad_timestamp_error(self):
        with self.assertRaises(ValueError):
            create_backup(self.data, self.backups, 3, "12-12")

    def test_frame6_restore_valid(self):
        backup = create_backup(self.data, self.backups, 3, "1")
        state = empty_state()
        state["users"]["new"] = {}
        save_state(state, self.data)
        restore_backup(backup, self.data)
        self.assertEqual(load_state(self.data), empty_state())

    def test_frame7_restore_missing_error(self):
        with self.assertRaises(StorageError):
            restore_backup(self.path("none.json"), self.data)

    def test_frame8_restore_corrupt_error(self):
        with open(self.path("bad.json"), "w") as handle:
            handle.write("garbage")
        with self.assertRaises(StorageError):
            restore_backup(self.path("bad.json"), self.data)


if __name__ == "__main__":
    unittest.main()
