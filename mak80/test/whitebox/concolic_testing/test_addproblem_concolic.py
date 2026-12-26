
import unittest
from datetime import datetime as D

from mak80.addproblem import add_problem

NOW = D(2027, 1, 1, 9)
START = D(2027, 1, 5, 10)


def con(problems=None):
    return {"start": START, "problems": problems or []}


def prob(**kw):
    p = {"id": "a", "title": "Sum", "time_limit": 2, "memory_mb": 256}
    p.update(kw)
    return p


class TestAddProblemConcolic(unittest.TestCase):

    def test_run1(self):
        ok, r = add_problem(con(), prob(), NOW)
        self.assertTrue(ok)
        self.assertEqual(r["problems"][0]["id"], "A")

    def test_run2(self):
        ok, r = add_problem(con([{"id": "B"}]), prob(), NOW)
        self.assertTrue(ok)
        self.assertEqual(len(r["problems"]), 2)

    def test_run3(self):
        self.assertEqual(add_problem(con([{"id": "A"}]), prob(), NOW), (False, "Duplicate problem id"))

    def test_run4(self):
        full = [{"id": str(i)} for i in range(26)]
        self.assertEqual(add_problem(con(full), prob(), NOW), (False, "Too many problems"))

    def test_run5(self):
        self.assertEqual(add_problem(con(), prob(memory_mb=8), NOW), (False, "Invalid memory limit"))

    def test_run6(self):
        self.assertEqual(add_problem(con(), prob(time_limit=20), NOW), (False, "Invalid time limit"))

    def test_run7(self):
        self.assertEqual(add_problem(con(), prob(title="x" * 101), NOW), (False, "Title too long"))

    def test_run8(self):
        self.assertEqual(add_problem(con(), prob(title=""), NOW), (False, "Title is required"))

    def test_run9(self):
        self.assertEqual(add_problem(con(), prob(id=""), NOW), (False, "Problem id is required"))

    def test_run10(self):
        self.assertEqual(add_problem(con(), "x", NOW), (False, "Invalid problem"))

    def test_run11(self):
        self.assertEqual(add_problem(con(), prob(), START), (False, "Contest already started"))

    def test_run12(self):
        self.assertEqual(add_problem("x", prob(), NOW), (False, "Invalid contest"))