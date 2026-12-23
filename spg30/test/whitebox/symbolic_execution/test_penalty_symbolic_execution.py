"""WHITE-BOX TESTING - Symbolic Execution (research component, Member D, story D4).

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

import unittest

from judge.scoring import calculate_penalty

# --- calculate_penalty(L, S, D, W) with len(L) <= 2 -------------------------
PENALTY_PATHS = [
    ("P1", lambda L, S, D, W: D <= 0, (["AC"], 0, 0, 20), ValueError),
    ("P2", lambda L, S, D, W: D > 0 and W < 0, (["AC"], 0, 60, -1), ValueError),
    ("P3", lambda L, S, D, W: D > 0 and W >= 0 and len(L) == 0, ([], 10, 60, 20), 0),
    ("P4", lambda L, S, D, W: D > 0 and W >= 0 and len(L) >= 1 and L[0] == "AC" and (S < 0 or S > D),
     (["AC"], 70, 60, 20), ValueError),
    ("P5", lambda L, S, D, W: D > 0 and W >= 0 and len(L) >= 1 and L[0] == "AC" and 0 <= S <= D,
     (["AC"], 10, 60, 20), 10),
    ("P6", lambda L, S, D, W: D > 0 and W >= 0 and L == ["CE"], (["CE"], 10, 60, 20), 0),
    ("P7", lambda L, S, D, W: D > 0 and W >= 0 and len(L) == 1 and L[0] not in ("AC", "CE"),
     (["WA"], 10, 60, 20), 0),
    ("P8", lambda L, S, D, W: D > 0 and W >= 0 and len(L) == 2 and L[0] not in ("AC", "CE")
     and L[1] == "AC" and 0 <= S <= D, (["WA", "AC"], 10, 60, 20), 30),
    ("P9", lambda L, S, D, W: D > 0 and W >= 0 and len(L) == 2 and L[0] == "CE"
     and L[1] == "AC" and 0 <= S <= D, (["CE", "AC"], 10, 60, 20), 10),
]


def _add_path_tests(cls, prefix, func, paths):
    """Create one test method per symbolic path: test_<prefix>_<path id>."""
    for name, condition, args, expected in paths:
        def test(self, name=name, args=args, expected=expected):
            satisfied = [n for n, pc, _, _ in paths if pc(*args)]
            self.assertEqual(satisfied, [name], "input must satisfy only its own path condition")
            if isinstance(expected, type) and issubclass(expected, Exception):
                self.assertRaises(expected, func, *args)
            else:
                self.assertEqual(func(*args), expected)
        test.__doc__ = "%s %s: solved input %r -> %r" % (prefix, name, args, expected)
        setattr(cls, "test_%s_%s" % (prefix, name), test)


class TestSymbolicScoring(unittest.TestCase):
    pass


_add_path_tests(TestSymbolicScoring, "penalty", calculate_penalty, PENALTY_PATHS)


if __name__ == "__main__":
    unittest.main()
