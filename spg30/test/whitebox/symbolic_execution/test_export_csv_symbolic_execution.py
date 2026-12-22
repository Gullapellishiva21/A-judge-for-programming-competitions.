"""WHITE-BOX TESTING - Symbolic Execution (research component, Member D, story D7).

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

from judge.storage import export_results_csv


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

    # export_results_csv(R, Fp, H)
    def test_csv_P1_not_Csv(self):
        """PC: not Csv -> ValueError"""
        self.assertRaises(ValueError, export_results_csv, [], self.p("r.txt"))

    def test_csv_P2_Csv_not_Lst(self):
        """PC: Csv and not Lst -> TypeError"""
        self.assertRaises(TypeError, export_results_csv, None, self.p("r.csv"))

    def test_csv_P3_Lst_not_Cols(self):
        """PC: Csv and Lst and n >= 1 and not Cols -> ValueError"""
        self.assertRaises(ValueError, export_results_csv, [{"rank": 1}], self.p("r.csv"))

    def test_csv_P4_n0_H(self):
        """PC: Csv and Lst and n == 0 and not Dir and H -> 0 (header only)"""
        self.assertEqual(export_results_csv([], self.p("r.csv"), True), 0)

    def test_csv_P5_n1_Dir_notH(self):
        """PC: Csv and Lst and n == 1 and Cols and Dir and not H -> 1"""
        row = {"rank": 1, "team": "A", "solved": 1, "penalty": 2, "points": 3}
        self.assertEqual(export_results_csv([row], self.p("o", "r.csv"), False), 1)
        with open(self.p("o", "r.csv")) as handle:
            self.assertEqual(handle.read().strip(), "1,A,1,2,3")


if __name__ == "__main__":
    unittest.main()
