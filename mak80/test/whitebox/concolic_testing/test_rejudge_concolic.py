
import unittest

from mak80.rejudge import calculate_score, rejudge_submission


def sub(m, v, p="A"):
    return {"problem": p, "minute": m, "verdict": v}


def subs():
    return [
        {"id": 1, "team": "T1", "problem": "A", "minute": 10, "verdict": "Wrong Answer"},
        {"id": 2, "team": "T2", "problem": "A", "minute": 12, "verdict": "Accepted"},
    ]


class TestRejudgeConcolic(unittest.TestCase):

    def test_run1(self):
        self.assertEqual(calculate_score([]), {"solved": 0, "penalty": 0})

    def test_run2(self):
        self.assertEqual(calculate_score([sub(10, "Accepted")]), {"solved": 1, "penalty": 10})

    def test_run3(self):
        self.assertEqual(calculate_score([sub(10, "Wrong Answer")]), {"solved": 0, "penalty": 0})

    def test_run4(self):
        self.assertEqual(calculate_score([sub(10, "Compile Error")]), {"solved": 0, "penalty": 0})

    def test_run5(self):
        self.assertEqual(calculate_score([sub(5, "Wrong Answer"), sub(10, "Accepted")]),
                         {"solved": 1, "penalty": 30})

    def test_run6(self):
        ok, r = rejudge_submission(subs(), 1, "Accepted")
        self.assertTrue(ok)
        self.assertEqual(r["before"], {"solved": 0, "penalty": 0})
        self.assertEqual(r["after"], {"solved": 1, "penalty": 10})

    def test_run7(self):
        ok, r = rejudge_submission(subs(), 2, "Wrong Answer")
        self.assertTrue(ok)
        self.assertEqual(r["before"], {"solved": 1, "penalty": 12})
        self.assertEqual(r["after"], {"solved": 0, "penalty": 0})

    def test_run8(self):
        self.assertEqual(rejudge_submission(subs(), 1, "Wrong Answer"), (False, "Verdict unchanged"))

    def test_run9(self):
        self.assertEqual(rejudge_submission(subs(), 99, "Accepted"), (False, "Submission not found"))

    def test_run10(self):
        self.assertEqual(rejudge_submission([{"id": 1}], 1, "Accepted"), (False, "Invalid submission"))

    def test_run11(self):
        self.assertEqual(rejudge_submission([1], 1, "Accepted"), (False, "Invalid submission"))

    def test_run12(self):
        self.assertEqual(rejudge_submission(subs(), 1, "Nope"), (False, "Invalid verdict"))

    def test_run13(self):
        self.assertEqual(rejudge_submission(subs(), 1, 5), (False, "Invalid verdict"))

    def test_run14(self):
        self.assertEqual(rejudge_submission("x", 1, "Accepted"), (False, "Invalid submissions"))