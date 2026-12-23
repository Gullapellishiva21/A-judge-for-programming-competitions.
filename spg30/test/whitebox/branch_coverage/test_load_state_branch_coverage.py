"""WHITE-BOX TESTING - Branch (decision) Coverage (Member D, story D2).

Technique: every decision B# in the code must be taken both ways (True and
False) at least once, including loop decisions (loop entered / loop skipped).
Test names give the decision and outcome, e.g. b3_true / b3_false.
Measured with ``coverage run --branch``.
"""

import json
import os
import shutil
import tempfile
import unittest

from judge.storage import StorageError, empty_state, load_state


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

    # load_state
    def test_load_b1_true(self):
        self.assertEqual(load_state(self.p("missing.json")), empty_state())

    def test_load_b2_true(self):
        self.assertEqual(load_state(self.write("e.json", "   ")), empty_state())

    def test_load_b3_true(self):
        self.assertRaises(StorageError, load_state, self.write("c.json", "[1,"))

    def test_load_b4_true_not_dict(self):
        self.assertRaises(StorageError, load_state, self.write("s.json", '"text"'))

    def test_load_b4_true_data_not_dict(self):
        self.assertRaises(StorageError, load_state, self.write("d.json", '{"version": 1, "data": []}'))

    def test_load_b5_true(self):
        self.assertRaises(StorageError, load_state, self.write("v.json", '{"version": 3, "data": {}}'))

    def test_load_b7_true_and_false(self):
        text = json.dumps({"version": 1, "data": {"users": {}, "teams": {}}})
        data = load_state(self.write("p.json", text))           # users: B7 False, others: B7 True
        self.assertEqual(data, empty_state())


if __name__ == "__main__":
    unittest.main()
