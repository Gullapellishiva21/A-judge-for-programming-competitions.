"""WHITE-BOX TESTING - Condition Coverage / MC/DC (Member D, story D2).

Technique: Modified Condition/Decision Coverage. Every COMPOUND decision
(one with ``and`` / ``or``) is listed with its atomic conditions c1, c2, ...
For each condition we include a pair of tests where ONLY that condition
changes and the decision outcome changes with it, showing that the condition
independently affects the decision. Python short-circuits, so "-" marks a
condition that is not evaluated.

For an OR of n conditions the MC/DC set is: all False, plus each single one True.
For an AND of 2 conditions the set is: (T,T), (F,-), (T,F).
"""

import os
import shutil
import tempfile
import unittest

from judge.storage import StorageError, empty_state, load_state


class TestStorageMCDC(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.folder, ignore_errors=True)

    def p(self, *parts):
        return os.path.join(self.folder, *parts)

    # load_state B4: c1 = payload not dict OR c2 = payload["data"] not dict
    def _write(self, name, text):
        with open(self.p(name), "w") as handle:
            handle.write(text)
        return self.p(name)

    def test_load_b4_c1_true(self):
        self.assertRaises(StorageError, load_state, self._write("a.json", "[]"))

    def test_load_b4_c1_false_c2_true(self):
        self.assertRaises(StorageError, load_state, self._write("b.json", '{"data": 5}'))

    def test_load_b4_all_false(self):
        self.assertEqual(load_state(self._write("c.json", '{"version": 1, "data": {}}')), empty_state())

    def test_load_single_conditions(self):
        self.assertEqual(load_state(self.p("none.json")), empty_state())                     # B1
        self.assertEqual(load_state(self._write("e.json", "")), empty_state())               # B2
        self.assertRaises(StorageError, load_state, self._write("x.json", "{"))              # B3
        self.assertRaises(StorageError, load_state, self._write("v.json", '{"data": {}}'))   # B5


if __name__ == "__main__":
    unittest.main()
