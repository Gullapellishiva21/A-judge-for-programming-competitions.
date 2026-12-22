"""WHITE-BOX TESTING - Branch (decision) Coverage (Member D, story D1).

Technique: every decision B# in the code must be taken both ways (True and
False) at least once, including loop decisions (loop entered / loop skipped).
Test names give the decision and outcome, e.g. b3_true / b3_false.
Measured with ``coverage run --branch``.
"""

import os
import shutil
import tempfile
import unittest

from judge.storage import empty_state, save_state


class TestStorageBranches(unittest.TestCase):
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

    # save_state
    def test_save_b1_true(self):
        self.assertRaises(TypeError, save_state, None, self.p("a.json"))

    def test_save_b2_true(self):
        self.assertRaises(ValueError, save_state, empty_state(), 42)

    def test_save_b3_true(self):
        self.assertRaises(ValueError, save_state, {"users": {}}, self.p("a.json"))

    def test_save_b4_true_and_false(self):
        save_state(empty_state(), self.p("sub", "a.json"))    # B4 True: folder created
        save_state(empty_state(), self.p("sub", "b.json"))    # B4 False: folder exists
        self.assertEqual(sorted(os.listdir(self.p("sub"))), ["a.json", "b.json"])

    def test_save_b4_false_no_directory_part(self):
        cwd = os.getcwd()
        os.chdir(self.folder)
        try:
            save_state(empty_state(), "plain.json")             # dirname == "" -> B4 False
        finally:
            os.chdir(cwd)
        self.assertTrue(os.path.exists(self.p("plain.json")))


if __name__ == "__main__":
    unittest.main()
