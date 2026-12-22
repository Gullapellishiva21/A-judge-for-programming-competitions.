"""WHITE-BOX TESTING - Concolic Testing (research component, Member D, story D3).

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

from judge.scoring import calculate_submission_score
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
    def test_calculate_submission_score(self):
        self.explore(calculate_submission_score, [
            (("AC", 3, 3, 90), 90.0, "V in VV, T>0, 0<=P<=T, M>0, V!=CE, V==AC, P==T -> negate P==T"),
            (("AC", 2, 3, 90), "ValueError", "... V==AC, P!=T -> negate V==AC"),
            (("WA", 2, 3, 90), 60.0, "... V!=AC -> negate V!=CE"),
            (("CE", 2, 3, 90), 0.0, "... V==CE -> negate M>0"),
            (("CE", 2, 3, 0), "ValueError", "M<=0 -> negate 0<=P<=T"),
            (("CE", 4, 3, 90), "ValueError", "P>T -> negate T>0"),
            (("CE", 0, 0, 90), "ValueError", "T<=0 -> negate V in VV"),
            (("XX", 0, 1, 90), "ValueError", "V not in VV -> all constraints negated, stop"),
        ])


if __name__ == "__main__":
    unittest.main()
