
import unittest

from mak80.icpc import calculate_team_score, rank_teams


def sub(m, v, p="A"):
    return {"problem": p, "minute": m, "verdict": v}


def score(subs):
    ok, r = calculate_team_score(subs)
    return ok, r["solved"], r["penalty"]


class TestIcpcConcolic(unittest.TestCase):

    def test_run1(self):
        self.assertEqual(score([sub(10, "Accepted")]), (True, 1, 10))

    def test_run2(self):
        self.assertEqual(score([sub(10, "Wrong Answer")]), (True, 0, 0))

    def test_run3(self):
        self.assertEqual(score([sub(10, "Compile Error")]), (True, 0, 0))

    def test_run4(self):
        self.assertEqual(score([sub(10, "Accepted"), sub(20, "Wrong Answer")]), (True, 1, 10))

    def test_run5(self):
        self.assertEqual(score([sub(5, "Wrong Answer"), sub(10, "Accepted")]), (True, 1, 30))

    def test_run6(self):
        self.assertEqual(calculate_team_score([sub(10, 5)]), (False, "Verdict is required"))

    def test_run7(self):
        self.assertEqual(calculate_team_score([sub(-1, "Accepted")]), (False, "Minute must be a number of 0 or more"))

    def test_run8(self):
        self.assertEqual(calculate_team_score([sub("x", "Accepted")]), (False, "Minute must be a number of 0 or more"))

    def test_run9(self):
        self.assertEqual(calculate_team_score([sub(10, "Accepted", "")]), (False, "Problem name is required"))

    def test_run10(self):
        self.assertEqual(calculate_team_score([1]), (False, "Each submission must be a dictionary"))

    def test_run11(self):
        self.assertEqual(calculate_team_score("x"), (False, "Submissions must be a list"))

    def test_run12(self):
        self.assertEqual(calculate_team_score([]), (True, {"solved": 0, "penalty": 0, "details": {}}))

    def test_run13(self):
        self.assertEqual(rank_teams({}), (True, []))

    def test_run14(self):
        self.assertEqual(rank_teams({"T1": "x"}), (False, "T1: Submissions must be a list"))

    def test_run15(self):
        self.assertEqual(rank_teams({"T1": [sub(10, "Accepted")]}),
                         (True, [{"rank": 1, "team": "T1", "solved": 1, "penalty": 10}]))

    def test_run16(self):
        teams = {"T1": [sub(10, "Accepted")], "T2": [sub(10, "Wrong Answer")]}
        self.assertEqual(rank_teams(teams), (True, [
            {"rank": 1, "team": "T1", "solved": 1, "penalty": 10},
            {"rank": 2, "team": "T2", "solved": 0, "penalty": 0}]))

    def test_run17(self):
        teams = {"T1": [sub(10, "Accepted")], "T2": [sub(10, "Accepted")]}
        self.assertEqual(rank_teams(teams), (True, [
            {"rank": 1, "team": "T1", "solved": 1, "penalty": 10},
            {"rank": 1, "team": "T2", "solved": 1, "penalty": 10}]))