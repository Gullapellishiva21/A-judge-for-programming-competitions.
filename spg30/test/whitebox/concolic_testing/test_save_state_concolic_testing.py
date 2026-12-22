"""WHITE-BOX TESTING - Concolic Testing (research component, Member D, story D1).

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

import os
import shutil
import tempfile
import unittest

from judge.storage import empty_state, save_state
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


class TestConcolicStorage(ConcolicTestCase):
    def setUp(self):
        self.folder = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.folder, ignore_errors=True)

    def p(self, *parts):
        return os.path.join(self.folder, *parts)

    def write(self, name, text):
        with open(self.p(name), "w") as handle:
            handle.write(text)
        return self.p(name)

    def test_save_state(self):
        outcome, _ = run_concrete(save_state, empty_state(), self.p("x.json"))
        self.assertIsInstance(outcome, int)
        self.explore(save_state, [
            ((empty_state(), self.p("n", "a.json")), outcome, "Dct, Str, K, Dir -> negate Dir"),
            ((empty_state(), self.p("b.json")), outcome, "not Dir -> negate K"),
            (({"users": {}}, self.p("c.json")), "ValueError", "not K -> negate Str"),
            ((empty_state(), self.p("c.txt")), "ValueError", "not Str -> negate Dct"),
            (([], self.p("c.json")), "TypeError", "not Dct -> stop"),
        ])


if __name__ == "__main__":
    unittest.main()
