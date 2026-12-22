"""WHITE-BOX TESTING - Path Coverage (Member D, story D1).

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

from judge.storage import empty_state, save_state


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

    # save_state: 5 paths
    def test_save_p1_B1T(self):
        self.assertRaises(TypeError, save_state, 1, self.p("a.json"))

    def test_save_p2_B2T(self):
        self.assertRaises(ValueError, save_state, {}, self.p("a"))

    def test_save_p3_B3T(self):
        self.assertRaises(ValueError, save_state, {"teams": {}}, self.p("a.json"))

    def test_save_p4_B4T(self):
        self.assertGreater(save_state(empty_state(), self.p("x", "a.json")), 0)

    def test_save_p5_B4F(self):
        self.assertGreater(save_state(empty_state(), self.p("a.json")), 0)


if __name__ == "__main__":
    unittest.main()
