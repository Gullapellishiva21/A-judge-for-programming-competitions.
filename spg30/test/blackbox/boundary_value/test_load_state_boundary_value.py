"""BLACK-BOX TESTING - Boundary Value Analysis (Member D, story D2).

Technique: for every numeric or size limit in the specification we test the
value just BELOW the boundary, ON the boundary and just ABOVE it
(off-point / on-point / in-point). Comments name the boundary being tested.

Tool: Python unittest (run with coverage.py).
"""

import os
import shutil
import tempfile
import unittest

from judge.storage import StorageError, empty_state, load_state, save_state


class TestStorageBoundaries(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.mkdtemp()
        self.data = os.path.join(self.folder, "data.json")
        save_state(empty_state(), self.data)

    def tearDown(self):
        shutil.rmtree(self.folder, ignore_errors=True)

    # boundary: file content empty vs one character of whitespace vs one valid object
    def test_load_zero_bytes(self):
        path = os.path.join(self.folder, "z.json")
        open(path, "w").close()
        self.assertEqual(load_state(path), empty_state())

    def test_load_whitespace_only(self):
        path = os.path.join(self.folder, "w.json")
        with open(path, "w") as handle:
            handle.write(" \n")
        self.assertEqual(load_state(path), empty_state())

    def test_load_one_character_invalid(self):
        path = os.path.join(self.folder, "c.json")
        with open(path, "w") as handle:
            handle.write("{")
        with self.assertRaises(StorageError):
            load_state(path)

    # boundary: format version 0 / 1 / 2 (only 1 is valid)
    def test_version_boundaries(self):
        for version, valid in ((0, False), (1, True), (2, False)):
            path = os.path.join(self.folder, "v%d.json" % version)
            with open(path, "w") as handle:
                handle.write('{"version": %d, "data": {}}' % version)
            if valid:
                self.assertEqual(load_state(path), empty_state())
            else:
                self.assertRaises(StorageError, load_state, path)


if __name__ == "__main__":
    unittest.main()
