"""WHITE-BOX TESTING - Concolic Testing (research component, Member D, story D4).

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

from judge.scoring import calculate_penalty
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
    def test_calculate_penalty(self):
        self.explore(calculate_penalty, [
            ((["WA", "AC"], 30, 120, 20), 50, "D>0, W>=0, L0!=AC, L0!=CE, L1==AC, 0<=S<=D -> negate L0!=CE"),
            ((["CE", "AC"], 30, 120, 20), 30, "L0==CE, L1==AC -> negate L1==AC"),
            ((["CE", "WA"], 30, 120, 20), 0, "L1!=AC, loop ends -> negate loop entry (len>0)"),
            (([], 30, 120, 20), 0, "len(L)==0 -> negate L0!=AC (first item is AC)"),
            ((["AC"], 30, 120, 20), 30, "L0==AC, 0<=S<=D -> negate S<=D"),
            ((["AC"], 130, 120, 20), "ValueError", "S>D -> negate W>=0"),
            ((["AC"], 30, 120, -5), "ValueError", "W<0 -> negate D>0"),
            ((["AC"], 30, 0, 20), "ValueError", "D<=0 -> stop"),
        ])


if __name__ == "__main__":
    unittest.main()
