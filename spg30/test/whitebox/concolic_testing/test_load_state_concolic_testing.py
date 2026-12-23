"""WHITE-BOX TESTING - Concolic Testing (research component, Member D, story D2).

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

import json
import os
import shutil
import tempfile
import unittest

from judge.storage import empty_state, load_state, save_state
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

    def test_load_state(self):
        good = self.p("good.json")
        save_state(empty_state(), good)
        self.explore(load_state, [
            ((good,), empty_state(), "X, not B, J, Dct, Ver, all K -> negate all K"),
            ((self.write("k.json", json.dumps({"version": 1, "data": {}})),), empty_state(),
             "some K missing -> negate Ver"),
            ((self.write("v.json", '{"version": 5, "data": {}}'),), "StorageError", "not Ver -> negate Dct"),
            ((self.write("d.json", "[]"),), "StorageError", "not Dct -> negate J"),
            ((self.write("j.json", "{{"),), "StorageError", "not J -> negate not B"),
            ((self.write("b.json", ""),), empty_state(), "B -> negate X"),
            ((self.p("none.json"),), empty_state(), "not X -> stop"),
        ])


if __name__ == "__main__":
    unittest.main()
