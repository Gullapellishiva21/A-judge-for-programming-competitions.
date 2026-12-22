"""BLACK-BOX TESTING - Category Partition (Member D, story D7).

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

from judge.storage import export_results_csv


class TempDirTestCase(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.folder, ignore_errors=True)

    def path(self, *parts):
        return os.path.join(self.folder, *parts)


# ---------------------------------------------------------------------------
# D7 export_results_csv(rows, path, include_header)
#   rows: empty | some | not a list [error] | row missing column [error]
#   path: .csv | other [error];  folder: exists | created;  header: yes | no
# ---------------------------------------------------------------------------
class TestExportCsvCP(TempDirTestCase):
    ROW = {"rank": 1, "team": "A", "solved": 2, "penalty": 30, "points": 150.0}

    def read(self, name):
        with open(self.path(name), encoding="utf-8") as handle:
            return handle.read().splitlines()

    def test_frame1_rows_with_header(self):
        self.assertEqual(export_results_csv([self.ROW], self.path("r.csv")), 1)
        self.assertEqual(self.read("r.csv"), ["rank,team,solved,penalty,points", "1,A,2,30,150.0"])

    def test_frame2_rows_without_header(self):
        export_results_csv([self.ROW], self.path("r.csv"), include_header=False)
        self.assertEqual(self.read("r.csv"), ["1,A,2,30,150.0"])

    def test_frame3_empty_rows_header_only(self):
        self.assertEqual(export_results_csv([], self.path("r.csv")), 0)
        self.assertEqual(len(self.read("r.csv")), 1)

    def test_frame4_folder_created(self):
        export_results_csv([self.ROW], self.path("out", "r.csv"))
        self.assertTrue(os.path.exists(self.path("out", "r.csv")))

    def test_frame5_wrong_extension_error(self):
        with self.assertRaises(ValueError):
            export_results_csv([self.ROW], self.path("r.txt"))

    def test_frame6_not_list_error(self):
        with self.assertRaises(TypeError):
            export_results_csv("rows", self.path("r.csv"))

    def test_frame7_missing_column_error(self):
        with self.assertRaises(ValueError):
            export_results_csv([{"rank": 1, "team": "A"}], self.path("r.csv"))


if __name__ == "__main__":
    unittest.main()
