"""BLACK-BOX TESTING - Boundary Value Analysis (Member D, story D1).

Technique: for every numeric or size limit in the specification we test the
value just BELOW the boundary, ON the boundary and just ABOVE it
(off-point / on-point / in-point). Comments name the boundary being tested.

Tool: Python unittest (run with coverage.py).
"""

import os
import shutil
import tempfile
import unittest

from judge.storage import empty_state, save_state


class TestStorageBoundaries(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.mkdtemp()
        self.data = os.path.join(self.folder, "data.json")
        save_state(empty_state(), self.data)

    def tearDown(self):
        shutil.rmtree(self.folder, ignore_errors=True)

    # boundary: path suffix exactly ".json" / ".csv"
    def test_save_path_exactly_json(self):
        self.assertGreater(save_state(empty_state(), os.path.join(self.folder, ".json")), 0)

    def test_save_path_json_plus_char_invalid(self):
        with self.assertRaises(ValueError):
            save_state(empty_state(), os.path.join(self.folder, "a.jsonx"))

    # boundary: required sections - all 5 present / 4 present (one missing)
    def test_sections_five_vs_four(self):
        self.assertGreater(save_state(empty_state(), os.path.join(self.folder, "five.json")), 0)
        four = empty_state()
        del four["submissions"]
        self.assertRaises(ValueError, save_state, four, os.path.join(self.folder, "four.json"))

    # boundary: state type - empty dict vs non-dict; path type str vs non-str
    def test_type_boundaries(self):
        self.assertRaises(ValueError, save_state, {}, os.path.join(self.folder, "a.json"))
        self.assertRaises(TypeError, save_state, None, os.path.join(self.folder, "a.json"))
        self.assertRaises(ValueError, save_state, empty_state(), None)


if __name__ == "__main__":
    unittest.main()
