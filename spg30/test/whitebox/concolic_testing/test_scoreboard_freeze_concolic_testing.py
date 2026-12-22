"""WHITE-BOX TESTING - Concolic Testing (research component, Member D, story D6).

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

from judge.scoring import is_visible_on_scoreboard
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
    def test_is_visible_on_scoreboard(self):
        self.explore(is_visible_on_scoreboard, [
            ((100, 180, 30, "contestant", False), True, "valid, R not staff, not Pub, F!=0, m<D-F -> negate m<D-F"),
            ((160, 180, 30, "contestant", False), False, "m>=D-F -> negate F!=0"),
            ((160, 180, 0, "contestant", False), True, "F==0 -> negate not Pub"),
            ((160, 180, 30, "contestant", True), True, "Pub -> negate R not staff"),
            ((160, 180, 30, "judge", False), True, "R staff -> negate 0<=m<=D"),
            ((200, 180, 30, "judge", False), "ValueError", "m>D -> negate 0<=F<=D"),
            ((100, 180, 200, "judge", False), "ValueError", "F>D -> negate D>0"),
            ((0, 0, 0, "judge", False), "ValueError", "D<=0 -> stop"),
        ])


if __name__ == "__main__":
    unittest.main()
