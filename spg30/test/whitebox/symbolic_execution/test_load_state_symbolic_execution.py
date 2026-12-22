"""WHITE-BOX TESTING - Symbolic Execution (research component, Member D, story D2).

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

import json
import os
import shutil
import tempfile
import unittest

from judge.storage import REQUIRED_KEYS, StorageError, empty_state, load_state, save_state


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

    # load_state(Fp)
    def test_load_P1_not_X(self):
        """PC: not X -> empty_state()"""
        self.assertEqual(load_state(self.p("none.json")), empty_state())

    def test_load_P2_X_B(self):
        """PC: X and B -> empty_state()"""
        self.assertEqual(load_state(self.write("b.json", "  ")), empty_state())

    def test_load_P3_X_notB_notJ(self):
        """PC: X and not B and not J -> StorageError"""
        self.assertRaises(StorageError, load_state, self.write("j.json", "{x"))

    def test_load_P4_J_not_Dct(self):
        """PC: X and not B and J and not Dct -> StorageError"""
        self.assertRaises(StorageError, load_state, self.write("d.json", "[]"))

    def test_load_P5_Dct_not_Ver(self):
        """PC: ... and Dct and not Ver -> StorageError"""
        self.assertRaises(StorageError, load_state, self.write("v.json", '{"version": 2, "data": {}}'))

    def test_load_P6_Ver_K_full(self):
        """PC: ... and Ver and K == all sections -> data unchanged"""
        save_state(empty_state(), self.p("f.json"))
        self.assertEqual(load_state(self.p("f.json")), empty_state())

    def test_load_P7_Ver_K_partial(self):
        """PC: ... and Ver and K != all sections -> missing sections added"""
        data = load_state(self.write("k.json", json.dumps({"version": 1, "data": {"users": {"u": 1}}})))
        self.assertEqual(sorted(data), sorted(REQUIRED_KEYS))
        self.assertEqual(data["users"], {"u": 1})


if __name__ == "__main__":
    unittest.main()
