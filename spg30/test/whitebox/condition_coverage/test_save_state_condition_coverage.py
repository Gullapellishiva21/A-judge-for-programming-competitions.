"""WHITE-BOX TESTING - Condition Coverage / MC/DC (Member D, story D1).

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

from judge.storage import empty_state, save_state


class TestStorageMCDC(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.folder, ignore_errors=True)

    def p(self, *parts):
        return os.path.join(self.folder, *parts)

    # save_state B2: c1 = not isinstance(path, str) OR c2 = not path.endswith(".json")
    def test_save_b2_c1_true(self):
        self.assertRaises(ValueError, save_state, empty_state(), None)

    def test_save_b2_c1_false_c2_true(self):
        self.assertRaises(ValueError, save_state, empty_state(), self.p("a.csv"))

    def test_save_b2_all_false(self):
        self.assertGreater(save_state(empty_state(), self.p("a.json")), 0)

    # save_state B4: c1 = directory (non-empty) AND c2 = not isdir(directory)
    def test_save_b4_c1_true_c2_true(self):
        save_state(empty_state(), self.p("new", "a.json"))
        self.assertTrue(os.path.isdir(self.p("new")))

    def test_save_b4_c1_true_c2_false(self):
        save_state(empty_state(), self.p("b.json"))
        self.assertTrue(os.path.exists(self.p("b.json")))

    def test_save_b4_c1_false(self):
        cwd = os.getcwd()
        os.chdir(self.folder)
        try:
            save_state(empty_state(), "c.json")
        finally:
            os.chdir(cwd)
        self.assertTrue(os.path.exists(self.p("c.json")))

    def test_save_single_conditions(self):
        self.assertRaises(TypeError, save_state, "x", self.p("a.json"))     # B1
        self.assertRaises(ValueError, save_state, {}, self.p("a.json"))     # B3

    # load_state B4: c1 = payload not dict OR c2 = payload["data"] not dict
    def _write(self, name, text):
        with open(self.p(name), "w") as handle:
            handle.write(text)
        return self.p(name)


if __name__ == "__main__":
    unittest.main()
