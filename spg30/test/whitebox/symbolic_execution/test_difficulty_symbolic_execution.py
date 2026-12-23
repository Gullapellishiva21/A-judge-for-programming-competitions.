"""WHITE-BOX TESTING - Symbolic Execution (research component, Member D, story D9).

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

from judge.scoring import classify_problem_difficulty


# --- classify_problem_difficulty(A, N, S, T) --------------------------------
def _valid_counts(A, N, S, T):
    return T > 0 and A >= 0 and N >= 0 and S >= 0 and A <= N and S <= T and S <= A

DIFFICULTY_PATHS = [
    ("P1", lambda A, N, S, T: T <= 0, (0, 0, 0, 0), ValueError),
    ("P2", lambda A, N, S, T: T > 0 and (A < 0 or N < 0 or S < 0), (0, -1, 0, 4), ValueError),
    ("P3", lambda A, N, S, T: T > 0 and A >= 0 and N >= 0 and S >= 0 and A > N, (3, 2, 0, 4), ValueError),
    ("P4", lambda A, N, S, T: T > 0 and 0 <= A <= N and N >= 0 and S >= 0 and (S > T or S > A),
     (1, 2, 2, 4), ValueError),
    ("P5", lambda A, N, S, T: _valid_counts(A, N, S, T) and N == 0, (0, 0, 0, 4), "Unattempted"),
    ("P6", lambda A, N, S, T: _valid_counts(A, N, S, T) and N != 0 and S / T >= 0.75, (3, 5, 3, 4), "Easy"),
    ("P7", lambda A, N, S, T: _valid_counts(A, N, S, T) and N != 0 and 0.40 <= S / T < 0.75,
     (2, 5, 2, 4), "Medium"),
    ("P8", lambda A, N, S, T: _valid_counts(A, N, S, T) and N != 0 and S / T < 0.40 and S > 0,
     (1, 5, 1, 4), "Hard"),
    ("P9", lambda A, N, S, T: _valid_counts(A, N, S, T) and N != 0 and S == 0, (0, 5, 0, 4), "Unsolved"),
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


_add_path_tests(TestSymbolicScoring, "difficulty", classify_problem_difficulty, DIFFICULTY_PATHS)


if __name__ == "__main__":
    unittest.main()
