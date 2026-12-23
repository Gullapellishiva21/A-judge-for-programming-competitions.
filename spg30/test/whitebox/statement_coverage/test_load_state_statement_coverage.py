"""WHITE-BOX TESTING - Statement Coverage (Member D, story D2).

Technique: read the code and choose the SMALLEST set of tests that makes every
statement execute at least once. Each test's comment lists which statements
(by the B# decision labels in judge/scoring.py and judge/storage.py) it reaches.
Goal: 100% statement coverage, measured with coverage.py.
"""

import json
import os
import shutil
import tempfile
import unittest

from judge.storage import StorageError, empty_state, load_state


class TestStorageStatements(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.folder, ignore_errors=True)

    def p(self, *parts):
        return os.path.join(self.folder, *parts)

    def test_load_state(self):                        # every return/raise and the repair line
        self.assertEqual(load_state(self.p("none.json")), empty_state())
        cases = {"e.json": "", "c.json": "{", "s.json": "[]", "v.json": '{"version": 0, "data": {}}',
                 "ok.json": json.dumps({"version": 1, "data": {"users": {}}})}
        for name, text in cases.items():
            with open(self.p(name), "w") as handle:
                handle.write(text)
        self.assertEqual(load_state(self.p("e.json")), empty_state())
        for name in ("c.json", "s.json", "v.json"):
            self.assertRaises(StorageError, load_state, self.p(name))
        self.assertEqual(load_state(self.p("ok.json")), empty_state())


if __name__ == "__main__":
    unittest.main()
