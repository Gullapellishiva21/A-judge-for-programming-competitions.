"""WHITE-BOX TESTING - Concolic Testing (research component, Member D, story D9).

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

from judge.scoring import classify_problem_difficulty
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
    def test_classify_problem_difficulty(self):
        self.explore(classify_problem_difficulty, [
            ((2, 10, 2, 8), "Hard", "valid, N!=0, S/T<0.40, S>0 -> negate S>0"),
            ((2, 10, 0, 8), "Unsolved", "S==0 -> negate S/T<0.40"),
            ((5, 10, 4, 8), "Medium", "0.40<=S/T<0.75 -> negate S/T<0.75"),
            ((7, 10, 6, 8), "Easy", "S/T>=0.75 -> negate N!=0"),
            ((0, 0, 0, 8), "Unattempted", "N==0 -> negate S<=A"),
            ((1, 10, 2, 8), "ValueError", "S>A -> negate A<=N"),
            ((11, 10, 2, 8), "ValueError", "A>N -> negate counts>=0"),
            ((-1, 10, 2, 8), "ValueError", "A<0 -> negate T>0"),
            ((1, 10, 1, 0), "ValueError", "T<=0 -> stop"),
        ])


if __name__ == "__main__":
    unittest.main()
