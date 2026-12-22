"""WHITE-BOX TESTING - Concolic Testing (research component, Member D, story D5).

How concolic testing was performed:
  1. Start with any CONCRETE input (iteration 1).
  2. Run the real code on it and, at the same time, record the SYMBOLIC
     path constraint of the path it took (here: the B# decisions observed,
     backed by the executed-line trace from concolic_helper.run_concrete).
  3. NEGATE the last not-yet-explored constraint of that path and SOLVE the new
     constraint to get the next concrete input.
  4. Repeat until every branch outcome has been negated (all paths explored).

Each ITERATIONS table row is: (concrete input, expected output,
"observed path constraint  ->  constraint negated for the next input").
Each test checks that (a) every output is as expected and (b) every iteration
executed a path that no earlier iteration executed (proved by the line trace).
"""

import unittest

from judge.scoring import rank_leaderboard
from .concolic_helper import run_concrete


class ConcolicTestCase(unittest.TestCase):
    def explore(self, func, iterations):
        seen = []
        for args, expected, note in iterations:
            with self.subTest(args=args, note=note):
                outcome, trace = run_concrete(func, *args)
                self.assertEqual(outcome, expected)
                self.assertNotIn(trace, seen, "iteration did not reach a new path")
                seen.append(trace)
        return seen


class TestConcolicScoring(ConcolicTestCase):
    def test_rank_leaderboard(self):
        self.explore(rank_leaderboard, [
            (([{"team": "A", "solved": 2, "penalty": 9}, {"team": "B", "solved": 1, "penalty": 4}],),
             [{"team": "A", "solved": 2, "penalty": 9, "rank": 1},
              {"team": "B", "solved": 1, "penalty": 4, "rank": 2}],
             "n=2, valid, key0!=key1 -> negate key0!=key1"),
            (([{"team": "A", "solved": 2, "penalty": 9}, {"team": "B", "solved": 2, "penalty": 9}],),
             [{"team": "A", "solved": 2, "penalty": 9, "rank": 1},
              {"team": "B", "solved": 2, "penalty": 9, "rank": 1}],
             "key0==key1 -> negate n>1"),
            (([{"team": "A", "solved": 2, "penalty": 9}],),
             [{"team": "A", "solved": 2, "penalty": 9, "rank": 1}], "n=1 -> negate values>=0"),
            (([{"team": "A", "solved": 2, "penalty": -9}],), "ValueError", "penalty<0 -> negate keys present"),
            (([{"team": "A", "solved": 2}],), "ValueError", "key missing -> negate n>0"),
            (([],), [], "n=0 -> stop"),
        ])


if __name__ == "__main__":
    unittest.main()
