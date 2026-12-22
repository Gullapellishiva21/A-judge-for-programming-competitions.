"""BLACK-BOX TESTING - Category Partition (Member D, story D1).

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

from judge.storage import empty_state, save_state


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
    def test_save_frame1_valid_existing_folder(self):
        self.assertGreater(save_state(empty_state(), self.path("d.json")), 0)
        self.assertTrue(os.path.exists(self.path("d.json")))

    def test_save_frame2_folder_created(self):
        save_state(empty_state(), self.path("new", "d.json"))
        self.assertTrue(os.path.exists(self.path("new", "d.json")))

    def test_save_frame3_not_dict_error(self):
        with self.assertRaises(TypeError):
            save_state(["users"], self.path("d.json"))

    def test_save_frame4_wrong_extension_error(self):
        with self.assertRaises(ValueError):
            save_state(empty_state(), self.path("d.txt"))

    def test_save_frame5_missing_section_error(self):
        with self.assertRaises(ValueError):
            save_state({"users": {}}, self.path("d.json"))


if __name__ == "__main__":
    unittest.main()
