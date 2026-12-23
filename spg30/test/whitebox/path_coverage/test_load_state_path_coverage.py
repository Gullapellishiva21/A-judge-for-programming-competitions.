"""WHITE-BOX TESTING - Path Coverage (Member D, story D2).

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

import json
import os
import shutil
import tempfile
import unittest

from judge.storage import StorageError, empty_state, load_state, save_state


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

    # load_state: 7 paths (repair loop: all present / some missing)
    def test_load_p1_B1T(self):
        self.assertEqual(load_state(self.p("no.json")), empty_state())

    def test_load_p2_B2T(self):
        self.assertEqual(load_state(self.write("e.json", "\n")), empty_state())

    def test_load_p3_B3T(self):
        self.assertRaises(StorageError, load_state, self.write("c.json", "nope"))

    def test_load_p4_B4T(self):
        self.assertRaises(StorageError, load_state, self.write("s.json", "123"))

    def test_load_p5_B5T(self):
        self.assertRaises(StorageError, load_state, self.write("v.json", '{"data": {}}'))

    def test_load_p6_all_sections_B7F(self):
        save_state(empty_state(), self.p("ok.json"))
        self.assertEqual(load_state(self.p("ok.json")), empty_state())

    def test_load_p7_sections_missing_B7T(self):
        text = json.dumps({"version": 1, "data": {}})
        self.assertEqual(load_state(self.write("m.json", text)), empty_state())


if __name__ == "__main__":
    unittest.main()
