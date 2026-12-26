
import unittest

from mak80.submissionhistory import filter_submissions

S = [
    {"id": 1, "team": "T1", "problem": "A", "minute": 10, "verdict": "Accepted"},
    {"id": 2, "team": "T2", "problem": "B", "minute": 20, "verdict": "Wrong Answer"},
]


def f(subs=None, **kw):
    return filter_submissions(S if subs is None else subs, **kw)


def ids(res):
    return [r["id"] for r in res[1]]


class TestHistoryConcolic(unittest.TestCase):

    def test_run1(self):
        self.assertEqual(ids(f()), [1, 2])

    def test_run2(self):
        self.assertEqual(ids(f(team="t1")), [1])

    def test_run3(self):
        self.assertEqual(ids(f(problem="B")), [2])

    def test_run4(self):
        self.assertEqual(ids(f(verdict="Accepted")), [1])

    def test_run5(self):
        self.assertEqual(ids(f(start_minute=15)), [2])

    def test_run6(self):
        self.assertEqual(ids(f(end_minute=15)), [1])

    def test_run7(self):
        self.assertEqual(ids(f(newest_first=True)), [2, 1])

    def test_run8(self):
        self.assertEqual(f([]), (True, []))

    def test_run9(self):
        self.assertEqual(filter_submissions("x"), (False, "Invalid submissions"))

    def test_run10(self):
        self.assertEqual(f([1]), (False, "Invalid submission"))

    def test_run11(self):
        self.assertEqual(f([{"id": 1}]), (False, "Invalid submission"))

    def test_run12(self):
        self.assertEqual(f([dict(S[0], team=5)]), (False, "Invalid submission"))

    def test_run13(self):
        self.assertEqual(f([dict(S[0], minute=-1)]), (False, "Invalid submission"))

    def test_run14(self):
        self.assertEqual(f([dict(S[0], verdict="Nope")]), (False, "Invalid submission"))

    def test_run15(self):
        self.assertEqual(f(team=""), (False, "Invalid filter"))

    def test_run16(self):
        self.assertEqual(f(problem=5), (False, "Invalid filter"))

    def test_run17(self):
        self.assertEqual(f(verdict="Nope"), (False, "Invalid verdict"))

    def test_run18(self):
        self.assertEqual(f(start_minute=-1), (False, "Invalid time range"))

    def test_run19(self):
        self.assertEqual(f(start_minute=30, end_minute=10), (False, "Invalid time range"))

    def test_run20(self):
        self.assertEqual(f(newest_first="yes"), (False, "Invalid order"))