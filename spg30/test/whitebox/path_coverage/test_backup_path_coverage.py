"""WHITE-BOX TESTING - Path Coverage (Member D, story D8).

Technique: draw each function's control-flow graph and list every
independent path from entry to exit. Loops are bounded to 0, 1 and 2
iterations (the usual "boundary-interior" rule) so the number of paths is
finite. Each test is one path, written as the sequence of decisions taken.

    calculate_submission_score   8 paths
    calculate_penalty            loop bounded -> 9 paths
    rank_leaderboard             loop bounded -> 7 paths
    is_visible_on_scoreboard     8 paths
    classify_problem_difficulty  9 paths
    save_state 5, load_state 7, export_results_csv 7, create_backup 6, restore_backup 3
"""

import os
import shutil
import tempfile
import unittest

from judge.storage import StorageError, create_backup, empty_state, restore_backup, save_state


class TestStoragePaths(unittest.TestCase):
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

    # create_backup: 6 paths (rotation loop 0, 1, 2 times)
    def test_backup_p1_B1T(self):
        self.assertRaises(StorageError, create_backup, self.p("no.json"), self.p("b"), 1, "1")

    def test_backup_p2_B2T(self):
        data = self.write("d.json", "{}")
        self.assertRaises(ValueError, create_backup, data, self.p("b"), -1, "1")

    def test_backup_p3_B3T(self):
        data = self.write("d.json", "{}")
        self.assertRaises(ValueError, create_backup, data, self.p("b"), 1, "x")

    def test_backup_p4_B4T_loop0(self):
        data = self.write("d.json", "{}")
        create_backup(data, self.p("b"), 2, "1")
        self.assertEqual(len(os.listdir(self.p("b"))), 1)

    def test_backup_p5_B4F_loop1(self):
        data = self.write("d.json", "{}")
        create_backup(data, self.p("b"), 5, "1")
        create_backup(data, self.p("b"), 1, "2")
        self.assertEqual(os.listdir(self.p("b")), ["judge_backup_2.json"])

    def test_backup_p6_B4F_loop2(self):
        data = self.write("d.json", "{}")
        create_backup(data, self.p("b"), 5, "1")
        create_backup(data, self.p("b"), 5, "2")
        create_backup(data, self.p("b"), 1, "3")
        self.assertEqual(os.listdir(self.p("b")), ["judge_backup_3.json"])

    # restore_backup: 3 paths
    def test_restore_p1_missing(self):
        self.assertRaises(StorageError, restore_backup, self.p("no.json"), self.p("d.json"))

    def test_restore_p2_corrupt(self):
        self.assertRaises(StorageError, restore_backup, self.write("bad.json", "{"), self.p("d.json"))

    def test_restore_p3_ok(self):
        save_state(empty_state(), self.p("good.json"))
        self.assertEqual(restore_backup(self.p("good.json"), self.p("d.json")), self.p("d.json"))


if __name__ == "__main__":
    unittest.main()
