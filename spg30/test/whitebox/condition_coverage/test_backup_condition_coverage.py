"""WHITE-BOX TESTING - Condition Coverage / MC/DC (Member D, story D8).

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

from judge.storage import StorageError, create_backup, empty_state, restore_backup, save_state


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

    # create_backup B2: c1 = not int OR c2 = max < 1 ; B3: c1 = not timestamp OR c2 = not digits
    def test_backup_conditions(self):
        data = self.p("d.json")
        save_state(empty_state(), data)
        folder = self.p("b")
        self.assertRaises(ValueError, create_backup, data, folder, 1.5, "1")    # B2 c1 T
        self.assertRaises(ValueError, create_backup, data, folder, 0, "1")      # B2 c1 F c2 T
        self.assertRaises(ValueError, create_backup, data, folder, 1, "")       # B3 c1 T
        self.assertRaises(ValueError, create_backup, data, folder, 1, "a1")     # B3 c1 F c2 T
        create_backup(data, folder, 1, "1_1")                                   # B2 F, B3 F, B4 T
        create_backup(data, folder, 1, "2_2")                                   # B4 F, B5 T
        self.assertEqual(os.listdir(folder), ["judge_backup_2_2.json"])
        self.assertRaises(StorageError, create_backup, self.p("no.json"), folder, 1, "1")   # B1
        self.assertRaises(StorageError, restore_backup, self.p("no.json"), data)
        self.assertEqual(restore_backup(os.path.join(folder, "judge_backup_2_2.json"), data), data)


if __name__ == "__main__":
    unittest.main()
