"""WHITE-BOX TESTING - Symbolic Execution (research component, Member D, story D6).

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

from judge.scoring import is_visible_on_scoreboard


# --- is_visible_on_scoreboard(m, D, F, R, Pub) ------------------------------
def _ok(m, D, F):
    return D > 0 and 0 <= F <= D and 0 <= m <= D

STAFF = ("admin", "judge")

VISIBLE_PATHS = [
    ("P1", lambda m, D, F, R, Pub: D <= 0, (0, 0, 0, "admin", False), ValueError),
    ("P2", lambda m, D, F, R, Pub: D > 0 and (F < 0 or F > D), (0, 60, 70, "admin", False), ValueError),
    ("P3", lambda m, D, F, R, Pub: D > 0 and 0 <= F <= D and (m < 0 or m > D), (61, 60, 10, "admin", False), ValueError),
    ("P4", lambda m, D, F, R, Pub: _ok(m, D, F) and R in STAFF, (55, 60, 10, "admin", False), True),
    ("P5", lambda m, D, F, R, Pub: _ok(m, D, F) and R not in STAFF and Pub, (55, 60, 10, "contestant", True), True),
    ("P6", lambda m, D, F, R, Pub: _ok(m, D, F) and R not in STAFF and not Pub and F == 0,
     (55, 60, 0, "contestant", False), True),
    ("P7", lambda m, D, F, R, Pub: _ok(m, D, F) and R not in STAFF and not Pub and F != 0 and m < D - F,
     (49, 60, 10, "contestant", False), True),
    ("P8", lambda m, D, F, R, Pub: _ok(m, D, F) and R not in STAFF and not Pub and F != 0 and m >= D - F,
     (50, 60, 10, "contestant", False), False),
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


_add_path_tests(TestSymbolicScoring, "visible", is_visible_on_scoreboard, VISIBLE_PATHS)


if __name__ == "__main__":
    unittest.main()
