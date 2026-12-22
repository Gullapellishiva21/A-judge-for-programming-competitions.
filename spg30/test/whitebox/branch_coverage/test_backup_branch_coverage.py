"""WHITE-BOX TESTING - Branch (decision) Coverage (Member D, story D8).

Technique: every decision B# in the code must be taken both ways (True and
False) at least once, including loop decisions (loop entered / loop skipped).
Test names give the decision and outcome, e.g. b3_true / b3_false.
Measured with ``coverage run --branch``.
"""

import os
import shutil
import tempfile
import unittest

from judge.storage import StorageError, create_backup, empty_state, restore_backup, save_state


class TestStorageBranches(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.folder, ignore_errors=True)

    def p(self, *parts):
        return os.path.join(self.folder, *parts)

    def write(self, name, text):
        with open(self.p(name), "w") as handle:
            handle.write(text)
        return self.p(name)

    # create_backup / restore_backup
    def test_backup_b1_true(self):
        self.assertRaises(StorageError, create_backup, self.p("none.json"), self.p("b"), 1, "1")

    def test_backup_b2_true(self):
        data = self.write("d.json", "{}")
        self.assertRaises(ValueError, create_backup, data, self.p("b"), "2", "1")

    def test_backup_b3_true(self):
        data = self.write("d.json", "{}")
        self.assertRaises(ValueError, create_backup, data, self.p("b"), 2, None)

    def test_backup_b4_true_b5_false_then_b4_false_b5_true(self):
        data = self.write("d.json", "{}")
        create_backup(data, self.p("b"), 1, "1")                 # B4 True, B5 False
        create_backup(data, self.p("b"), 1, "2")                 # B4 False, B5 True once
        self.assertEqual(os.listdir(self.p("b")), ["judge_backup_2.json"])

    def test_restore_b1_true(self):
        self.assertRaises(StorageError, restore_backup, self.p("none.json"), self.p("d.json"))

    def test_restore_b1_false(self):
        save_state(empty_state(), self.p("good.json"))
        self.assertEqual(restore_backup(self.p("good.json"), self.p("d.json")), self.p("d.json"))


if __name__ == "__main__":
    unittest.main()
