"""WHITE-BOX TESTING - Symbolic Execution (research component, Member D, story D5).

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

from judge.scoring import rank_leaderboard


# --- rank_leaderboard(E) with len(E) <= 2 -----------------------------------
def _valid(e):
    return "team" in e and "solved" in e and "penalty" in e

RANK_PATHS = [
    ("P1", lambda E: len(E) == 0, ([],), []),
    ("P2", lambda E: len(E) >= 1 and not _valid(E[0]), ([{"team": "A"}],), ValueError),
    ("P3", lambda E: len(E) >= 1 and _valid(E[0]) and (E[0]["solved"] < 0 or E[0]["penalty"] < 0),
     ([{"team": "A", "solved": -1, "penalty": 0}],), ValueError),
    ("P4", lambda E: len(E) == 1 and _valid(E[0]) and E[0]["solved"] >= 0 and E[0]["penalty"] >= 0,
     ([{"team": "A", "solved": 1, "penalty": 5}],), [{"team": "A", "solved": 1, "penalty": 5, "rank": 1}]),
    ("P5", lambda E: len(E) == 2 and all(_valid(e) and e["solved"] >= 0 and e["penalty"] >= 0 for e in E)
     and (E[0]["solved"], E[0]["penalty"]) != (E[1]["solved"], E[1]["penalty"]),
     ([{"team": "A", "solved": 1, "penalty": 5}, {"team": "B", "solved": 2, "penalty": 9}],),
     [{"team": "B", "solved": 2, "penalty": 9, "rank": 1}, {"team": "A", "solved": 1, "penalty": 5, "rank": 2}]),
    ("P6", lambda E: len(E) == 2 and all(_valid(e) and e["solved"] >= 0 and e["penalty"] >= 0 for e in E)
     and (E[0]["solved"], E[0]["penalty"]) == (E[1]["solved"], E[1]["penalty"]),
     ([{"team": "B", "solved": 1, "penalty": 5}, {"team": "A", "solved": 1, "penalty": 5}],),
     [{"team": "A", "solved": 1, "penalty": 5, "rank": 1}, {"team": "B", "solved": 1, "penalty": 5, "rank": 1}]),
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


_add_path_tests(TestSymbolicScoring, "rank", rank_leaderboard, RANK_PATHS)


if __name__ == "__main__":
    unittest.main()
