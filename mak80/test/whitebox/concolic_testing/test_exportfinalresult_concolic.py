
import json
import unittest

from mak80.exportfinalresult import export_results_report


def row(t, s, p):
    return {"team": t, "solved": s, "penalty": p}


def exp(st, name="C", fmt="text"):
    return export_results_report(st, name, fmt)


BAD = (False, "Invalid standings")


class TestExportConcolic(unittest.TestCase):

    def test_run1(self):
        self.assertEqual(exp([row("T1", 2, 30)]), (True, "Final results: C\n1. T1 - solved 2, penalty 30"))

    def test_run2(self):
        self.assertEqual(exp([]), (True, "Final results: C\nNo teams"))

    def test_run3(self):
        ok, text = exp([row("T1", 2, 30)], fmt="json")
        data = json.loads(text)
        self.assertEqual((ok, data["contest"], data["results"][0]["rank"]), (True, "C", 1))

    def test_run4(self):
        self.assertEqual(exp([row("T1", 2, 30)], fmt="csv"), (True, "rank,team,solved,penalty\n1,T1,2,30"))

    def test_run5(self):
        ok, t = exp([row("T1", 2, 30), row("T2", 2, 30)])
        self.assertEqual(t.split("\n")[1:], ["1. T1 - solved 2, penalty 30", "1. T2 - solved 2, penalty 30"])

    def test_run6(self):
        ok, t = exp([row("T2", 1, 10), row("T1", 2, 30)])
        self.assertEqual(t.split("\n")[1:], ["1. T1 - solved 2, penalty 30", "2. T2 - solved 1, penalty 10"])

    def test_run7(self):
        ok, t = exp([row("T1", 2, 30), row("T2", 2, 40)])
        self.assertEqual(t.split("\n")[1:], ["1. T1 - solved 2, penalty 30", "2. T2 - solved 2, penalty 40"])

    def test_run8(self):
        self.assertEqual(exp([row("T1", 1, 10), row("t1", 1, 20)]), (False, "Duplicate team"))

    def test_run9(self):
        self.assertEqual(exp([row("T1", 1, -1)]), BAD)

    def test_run10(self):
        self.assertEqual(exp([row("T1", 1, "x")]), BAD)

    def test_run11(self):
        self.assertEqual(exp([row("T1", True, 10)]), BAD)

    def test_run12(self):
        self.assertEqual(exp([row("T1", -1, 10)]), BAD)

    def test_run13(self):
        self.assertEqual(exp([row("", 1, 10)]), BAD)

    def test_run14(self):
        self.assertEqual(exp([{"team": "T1"}]), BAD)

    def test_run15(self):
        self.assertEqual(exp([1]), BAD)

    def test_run16(self):
        self.assertEqual(exp("x"), BAD)

    def test_run17(self):
        self.assertEqual(exp([], fmt="xml"), (False, "Invalid format"))

    def test_run18(self):
        self.assertEqual(exp([], name=""), (False, "Invalid contest name"))