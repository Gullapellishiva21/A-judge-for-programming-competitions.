"""WHITE-BOX TESTING - Symbolic Execution (research component, Member D, story D3).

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

from judge.scoring import VALID_VERDICTS, calculate_submission_score

VV = VALID_VERDICTS

# --- calculate_submission_score(V, P, T, M) ---------------------------------
SCORE_PATHS = [
    ("P1", lambda V, P, T, M: V not in VV, ("OK", 1, 2, 10), ValueError),
    ("P2", lambda V, P, T, M: V in VV and T <= 0, ("WA", 0, 0, 10), ValueError),
    ("P3", lambda V, P, T, M: V in VV and T > 0 and (P < 0 or P > T), ("WA", 3, 2, 10), ValueError),
    ("P4", lambda V, P, T, M: V in VV and T > 0 and 0 <= P <= T and M <= 0, ("WA", 1, 2, 0), ValueError),
    ("P5", lambda V, P, T, M: V == "CE" and T > 0 and 0 <= P <= T and M > 0, ("CE", 1, 2, 10), 0.0),
    ("P6", lambda V, P, T, M: V == "AC" and T > 0 and 0 <= P <= T and M > 0 and P != T,
     ("AC", 1, 2, 10), ValueError),
    ("P7", lambda V, P, T, M: V == "AC" and T > 0 and P == T and M > 0, ("AC", 2, 2, 10), 10.0),
    ("P8", lambda V, P, T, M: V in ("WA", "TLE", "RE") and T > 0 and 0 <= P <= T and M > 0,
     ("TLE", 1, 2, 10), 5.0),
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


_add_path_tests(TestSymbolicScoring, "score", calculate_submission_score, SCORE_PATHS)


if __name__ == "__main__":
    unittest.main()
