"""WHITE-BOX TESTING - Statement Coverage (Member D, story D8).

Technique: read the code and choose the SMALLEST set of tests that makes every
statement execute at least once. Each test's comment lists which statements
(by the B# decision labels in judge/scoring.py and judge/storage.py) it reaches.
Goal: 100% statement coverage, measured with coverage.py.
"""

import os
import shutil
import tempfile
import unittest

from judge.storage import StorageError, create_backup, empty_state, restore_backup, save_state


class TestStorageStatements(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.folder, ignore_errors=True)

    def p(self, *parts):
        return os.path.join(self.folder, *parts)

    def test_backup_and_restore(self):                # B1..B3 raise; B4 makedirs; B5 rotation; restore
        data = self.p("d.json")
        save_state(empty_state(), data)
        self.assertRaises(StorageError, create_backup, self.p("x.json"), self.p("b"), 1, "1")
        self.assertRaises(ValueError, create_backup, data, self.p("b"), 0, "1")
        self.assertRaises(ValueError, create_backup, data, self.p("b"), 1, "x")
        create_backup(data, self.p("b"), 1, "1")
        latest = create_backup(data, self.p("b"), 1, "2")
        self.assertEqual(os.listdir(self.p("b")), ["judge_backup_2.json"])
        self.assertRaises(StorageError, restore_backup, self.p("x.json"), data)
        self.assertEqual(restore_backup(latest, data), data)


if __name__ == "__main__":
    unittest.main()
