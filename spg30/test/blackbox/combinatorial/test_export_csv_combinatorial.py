"""BLACK-BOX TESTING - Combinatorial (pairwise / all-pairs) testing (Member D, story D7).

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

from judge.storage import export_results_csv


class TestStoragePairwise(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.folder, ignore_errors=True)

    def path(self, *parts):
        return os.path.join(self.folder, *parts)

    def test_export_csv_pairwise(self):
        """Factors: rows {empty, one, bad} x header {yes, no} x folder {exists, new}."""
        good = {"rank": 1, "team": "A", "solved": 1, "penalty": 9, "points": 50}
        bad = {"rank": 1}
        table = [
            ([], True, False, 1), ([], False, True, 0), ([good], True, True, 2),
            ([good], False, False, 1), ([bad], True, False, ValueError), ([bad], False, True, ValueError),
        ]
        for index, (rows, header, new_folder, expected) in enumerate(table):
            target = self.path("n%d" % index, "r.csv") if new_folder else self.path("r%d.csv" % index)
            with self.subTest(row=index):
                if expected is ValueError:
                    with self.assertRaises(ValueError):
                        export_results_csv(rows, target, header)
                else:
                    export_results_csv(rows, target, header)
                    with open(target) as handle:
                        self.assertEqual(len(handle.read().splitlines()), expected)


if __name__ == "__main__":
    unittest.main()
