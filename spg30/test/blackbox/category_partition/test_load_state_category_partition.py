"""BLACK-BOX TESTING - Category Partition (Member D, story D2).

Technique: for every function we split each input into CATEGORIES, list the
CHOICES of each category from the user-story specification only (not the
code), mark error choices [error] / single choices [single], and build one
TEST FRAME per meaningful combination. Each test method name is the frame.

Tool: Python unittest (run with coverage.py).
"""

import json
import os
import shutil
import tempfile
import unittest

from judge.storage import StorageError, empty_state, load_state, save_state


class TempDirTestCase(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.folder, ignore_errors=True)

    def path(self, *parts):
        return os.path.join(self.folder, *parts)


# ---------------------------------------------------------------------------
# D1 save_state / D2 load_state
#   save: state type (dict | not dict [error]) x sections (all | missing [error])
#         x path (.json | other [error]) x folder (exists | must be created)
#   load: file (missing | empty | valid | invalid JSON | wrong shape | wrong version
#         | sections missing)
# ---------------------------------------------------------------------------
class TestSaveLoadCP(TempDirTestCase):
    def test_load_frame1_missing_file(self):
        self.assertEqual(load_state(self.path("none.json")), empty_state())

    def test_load_frame2_empty_file(self):
        open(self.path("e.json"), "w").close()
        self.assertEqual(load_state(self.path("e.json")), empty_state())

    def test_load_frame3_round_trip(self):
        state = empty_state()
        state["users"]["amy"] = {"role": "admin"}
        save_state(state, self.path("d.json"))
        self.assertEqual(load_state(self.path("d.json")), state)

    def test_load_frame4_invalid_json_error(self):
        with open(self.path("bad.json"), "w") as handle:
            handle.write("{not json")
        with self.assertRaises(StorageError):
            load_state(self.path("bad.json"))

    def test_load_frame5_wrong_shape_error(self):
        with open(self.path("shape.json"), "w") as handle:
            json.dump([1, 2], handle)
        with self.assertRaises(StorageError):
            load_state(self.path("shape.json"))

    def test_load_frame6_wrong_version_error(self):
        with open(self.path("v.json"), "w") as handle:
            json.dump({"version": 99, "data": {}}, handle)
        with self.assertRaises(StorageError):
            load_state(self.path("v.json"))

    def test_load_frame7_missing_sections_repaired(self):
        with open(self.path("p.json"), "w") as handle:
            json.dump({"version": 1, "data": {"users": {"x": {}}}}, handle)
        data = load_state(self.path("p.json"))
        self.assertEqual(data["users"], {"x": {}})
        self.assertEqual(data["teams"], {})


if __name__ == "__main__":
    unittest.main()
