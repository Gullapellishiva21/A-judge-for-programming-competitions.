"""WHITE-BOX TESTING - Concolic Testing (research component, Member D, story D8).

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

from judge.storage import create_backup, empty_state, restore_backup, save_state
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

    def test_create_backup_and_restore(self):
        data = self.p("d.json")
        save_state(empty_state(), data)
        first = os.path.join(self.p("b"), "judge_backup_1.json")
        second = os.path.join(self.p("b"), "judge_backup_2.json")
        self.explore(create_backup, [
            ((data, self.p("b"), 1, "1"), first, "X, I, Ts, folder missing, k<=Mx -> negate k<=Mx"),
            ((data, self.p("b"), 1, "2"), second, "folder exists, k>Mx (1 deletion) -> negate Ts"),
            ((data, self.p("b"), 1, "x"), "ValueError", "not Ts -> negate I"),
            ((data, self.p("b"), 0, "1"), "ValueError", "not I -> negate X"),
            ((self.p("no.json"), self.p("b"), 1, "1"), "StorageError", "not X -> stop"),
        ])
        self.explore(restore_backup, [
            ((second, data), data, "X, V -> negate V"),
            ((self.write("bad.json", "{"), data), "StorageError", "not V -> negate X"),
            ((self.p("no.json"), data), "StorageError", "not X -> stop"),
        ])


if __name__ == "__main__":
    unittest.main()
