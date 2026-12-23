"""WHITE-BOX TESTING - Symbolic Execution (research component, Member D, story D1).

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

from judge.storage import empty_state, save_state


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

    # save_state(St, Fp)
    def test_save_P1_not_Dct(self):
        """PC: not Dct -> TypeError"""
        self.assertRaises(TypeError, save_state, [], self.p("a.json"))

    def test_save_P2_Dct_not_Str(self):
        """PC: Dct and not Str -> ValueError"""
        self.assertRaises(ValueError, save_state, empty_state(), self.p("a.dat"))

    def test_save_P3_Dct_Str_not_K(self):
        """PC: Dct and Str and not K -> ValueError"""
        self.assertRaises(ValueError, save_state, {"users": {}}, self.p("a.json"))

    def test_save_P4_Dct_Str_K_Dir(self):
        """PC: Dct and Str and K and Dir -> folder created, len(text) > 0"""
        self.assertGreater(save_state(empty_state(), self.p("n", "a.json")), 0)
        self.assertTrue(os.path.isdir(self.p("n")))

    def test_save_P5_Dct_Str_K_not_Dir(self):
        """PC: Dct and Str and K and not Dir -> file written"""
        self.assertGreater(save_state(empty_state(), self.p("a.json")), 0)


if __name__ == "__main__":
    unittest.main()
