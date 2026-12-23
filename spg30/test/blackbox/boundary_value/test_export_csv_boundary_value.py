"""BLACK-BOX TESTING - Boundary Value Analysis (Member D, story D7).

Technique: for every numeric or size limit in the specification we test the
value just BELOW the boundary, ON the boundary and just ABOVE it
(off-point / on-point / in-point). Comments name the boundary being tested.

Tool: Python unittest (run with coverage.py).
"""

import os
import shutil
import tempfile
import unittest

from judge.storage import empty_state, export_results_csv, save_state


class TestStorageBoundaries(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.mkdtemp()
        self.data = os.path.join(self.folder, "data.json")
        save_state(empty_state(), self.data)

    def tearDown(self):
        shutil.rmtree(self.folder, ignore_errors=True)

    # boundary: CSV with 0, 1 and 2 rows
    def test_csv_row_counts(self):
        row = {"rank": 1, "team": "A", "solved": 0, "penalty": 0, "points": 0}
        for count in (0, 1, 2):
            path = os.path.join(self.folder, "r%d.csv" % count)
            self.assertEqual(export_results_csv([row] * count, path), count)

    # boundary: CSV row with all 5 columns vs 4 columns; ".csv" vs ".csvx"
    def test_csv_column_and_suffix_boundaries(self):
        full = {"rank": 1, "team": "A", "solved": 0, "penalty": 0, "points": 0}
        four = dict(full)
        del four["points"]
        self.assertEqual(export_results_csv([full], os.path.join(self.folder, "new", "a.csv")), 1)
        self.assertRaises(ValueError, export_results_csv, [four], os.path.join(self.folder, "b.csv"))
        self.assertRaises(ValueError, export_results_csv, [full], os.path.join(self.folder, "b.csvx"))
        self.assertRaises(TypeError, export_results_csv, None, os.path.join(self.folder, "b.csv"))


if __name__ == "__main__":
    unittest.main()
