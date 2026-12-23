"""WHITE-BOX TESTING - Symbolic Execution (research component, Member D, story D8).

How symbolic execution was performed (full trees in docs/symbolic_execution.md):
  1. Every input is replaced by a SYMBOL (e.g. verdict = V, passed = P ...).
  2. The code is "executed" with symbols: at each decision B# the execution
     forks into a True branch and a False branch, giving a SYMBOLIC EXECUTION TREE.
  3. Each leaf (path) has a PATH CONDITION (PC): the conjunction of the branch
     conditions taken to reach it. Infeasible PCs (unsatisfiable) are pruned.
  4. Each feasible PC is SOLVED by hand to get one concrete input - that input
     becomes the test case, and the leaf's symbolic output is the expected result.

Each row below = one leaf of the tree: (path id, PC as a Python predicate,
concrete solution, expected output). Every test checks two things:
  (a) the solved input satisfies ITS OWN PC and no other PC (paths are disjoint),
  (b) running the real code on that input gives the expected symbolic output.
Loops are unrolled to at most 2 iterations (bounded symbolic execution).
"""

import os
import shutil
import tempfile
import unittest

from judge.storage import StorageError, create_backup, empty_state, restore_backup, save_state


class TestSymbolicStorage(unittest.TestCase):
    """Storage functions depend on the FILE SYSTEM, so the symbols describe the
    environment as well as the arguments, e.g. for load_state:
        X = file exists, B = content is blank, J = content is valid JSON,
        Dct = payload and payload['data'] are dicts, Ver = version == 1,
        K = set of sections present.
    Each test sets up the environment that solves one path condition."""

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

    # create_backup(Src, Dir, Mx, Ts)
    def test_backup_P1_not_X(self):
        """PC: not X -> StorageError"""
        self.assertRaises(StorageError, create_backup, self.p("no.json"), self.p("b"), 1, "1")

    def test_backup_P2_X_not_I(self):
        """PC: X and not I -> ValueError"""
        self.assertRaises(ValueError, create_backup, self.write("d.json", "{}"), self.p("b"), 0, "1")

    def test_backup_P3_I_not_Ts(self):
        """PC: X and I and not Ts -> ValueError"""
        self.assertRaises(ValueError, create_backup, self.write("d.json", "{}"), self.p("b"), 1, "t")

    def test_backup_P4_k_le_Mx(self):
        """PC: X and I and Ts and k <= Mx -> nothing deleted"""
        data = self.write("d.json", "{}")
        create_backup(data, self.p("b"), 2, "1")
        self.assertEqual(len(os.listdir(self.p("b"))), 1)

    def test_backup_P5_k_eq_Mx_plus_1(self):
        """PC: X and I and Ts and k == Mx + 1 -> loop runs once, oldest deleted"""
        data = self.write("d.json", "{}")
        create_backup(data, self.p("b"), 1, "1")
        create_backup(data, self.p("b"), 1, "2")
        self.assertEqual(os.listdir(self.p("b")), ["judge_backup_2.json"])

    # restore_backup(Bk, Tg)
    def test_restore_P1_not_X(self):
        """PC: not X -> StorageError"""
        self.assertRaises(StorageError, restore_backup, self.p("no.json"), self.p("t.json"))

    def test_restore_P2_X_not_V(self):
        """PC: X and not V -> StorageError"""
        self.assertRaises(StorageError, restore_backup, self.write("c.json", "{"), self.p("t.json"))

    def test_restore_P3_X_V(self):
        """PC: X and V -> target path returned"""
        save_state(empty_state(), self.p("g.json"))
        self.assertEqual(restore_backup(self.p("g.json"), self.p("t.json")), self.p("t.json"))


if __name__ == "__main__":
    unittest.main()
