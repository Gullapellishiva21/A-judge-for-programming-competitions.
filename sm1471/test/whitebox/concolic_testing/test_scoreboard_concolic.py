
import unittest

import sm1471.scoreboard as sc


def sub(team, problem, minute, verdict):
    return {"team": team, "problem": problem, "minute": minute, "verdict": verdict}


class TestScoreboardConcolic(unittest.TestCase):
    def test_run1(self):
        self.assertTrue(sc._is_minute(5))

    def test_run2(self):
        self.assertTrue(sc._is_minute(0))

    def test_run3(self):
        self.assertFalse(sc._is_minute(-1))

    def test_run4(self):
        self.assertFalse(sc._is_minute(True))

    def test_run5(self):
        self.assertFalse(sc._is_minute('5'))

    def test_run6(self):
        self.assertFalse(sc._is_minute(2.5))

    def test_run7(self):
        self.assertEqual(sc.is_frozen(10, 5), (True, True))

    def test_run8(self):
        self.assertEqual(sc.is_frozen(3, 5), (True, False))

    def test_run9(self):
        self.assertEqual(sc.is_frozen(5, 5), (True, True))

    def test_run10(self):
        self.assertEqual(sc.is_frozen(10, None), (True, False))

    def test_run11(self):
        self.assertEqual(sc.is_frozen(10, 'x'), (False, 'Invalid freeze minute'))

    def test_run12(self):
        self.assertEqual(sc.is_frozen(10, -1), (False, 'Invalid freeze minute'))

    def test_run13(self):
        self.assertEqual(sc.is_frozen(-1, 5), (False, 'Invalid current minute'))

    def test_run14(self):
        self.assertEqual(sc.is_frozen('x', 5), (False, 'Invalid current minute'))

    def test_run15(self):
        self.assertEqual(sc.is_frozen(True, None), (False, 'Invalid current minute'))

    def test_run16(self):
        self.assertEqual(sc.build_scoreboard([sub('T1', 'A', 10, 'AC')], 100), (True, [{'team': 'T1', 'solved': 1, 'penalty': 10}]))

    def test_run17(self):
        self.assertEqual(sc.build_scoreboard([], 100), (True, []))

    def test_run18(self):
        self.assertEqual(sc.build_scoreboard([sub('T1', 'A', 5, 'WA'), sub('T1', 'A', 10, 'AC')], 100), (True, [{'team': 'T1', 'solved': 1, 'penalty': 30}]))

    def test_run19(self):
        self.assertEqual(sc.build_scoreboard([sub('T1', 'A', 5, 'CE'), sub('T1', 'A', 10, 'AC')], 100), (True, [{'team': 'T1', 'solved': 1, 'penalty': 10}]))

    def test_run20(self):
        self.assertEqual(sc.build_scoreboard([sub('T1', 'A', 10, 'AC'), sub('T1', 'A', 20, 'WA'), sub('T1', 'A', 30, 'AC')], 100), (True, [{'team': 'T1', 'solved': 1, 'penalty': 10}]))

    def test_run21(self):
        self.assertEqual(sc.build_scoreboard([sub('T1', 'A', 5, 'WA')], 100), (True, [{'team': 'T1', 'solved': 0, 'penalty': 0}]))

    def test_run22(self):
        self.assertEqual(sc.build_scoreboard([sub('T1', 'A', 10, 'WA'), sub('T1', 'A', 10, 'AC')], 100), (True, [{'team': 'T1', 'solved': 1, 'penalty': 10}]))

    def test_run23(self):
        self.assertEqual(sc.build_scoreboard([sub('T1', 'A', 10, 'AC'), sub('T1', 'B', 30, 'AC')], 40, 20), (True, [{'team': 'T1', 'solved': 1, 'penalty': 10}]))

    def test_run24(self):
        self.assertEqual(sc.build_scoreboard([sub('T2', 'A', 25, 'AC')], 40, 20), (True, [{'team': 'T2', 'solved': 0, 'penalty': 0}]))

    def test_run25(self):
        self.assertEqual(sc.build_scoreboard([sub('T1', 'A', 10, 'AC'), sub('T1', 'B', 30, 'AC')], 40, 20, 'admin'), (True, [{'team': 'T1', 'solved': 2, 'penalty': 40}]))

    def test_run26(self):
        self.assertEqual(sc.build_scoreboard([sub('T1', 'A', 5, 'AC'), sub('T1', 'B', 15, 'AC')], 10, 20), (True, [{'team': 'T1', 'solved': 2, 'penalty': 20}]))

    def test_run27(self):
        self.assertEqual(sc.build_scoreboard([sub('T1', 'A', 5, 'AC'), sub('T1', 'B', 15, 'AC')], 100, None), (True, [{'team': 'T1', 'solved': 2, 'penalty': 20}]))

    def test_run28(self):
        self.assertEqual(sc.build_scoreboard([sub('T1', 'A', 20, 'AC')], 20, 20), (True, [{'team': 'T1', 'solved': 0, 'penalty': 0}]))

    def test_run29(self):
        self.assertEqual(sc.build_scoreboard([sub('T1', 'A', 10, 'AC'), sub('T2', 'A', 10, 'AC'), sub('T2', 'B', 20, 'AC')], 100)[1][0]['team'], 'T2')

    def test_run30(self):
        self.assertEqual([r['team'] for r in sc.build_scoreboard([sub('T1', 'A', 30, 'AC'), sub('T2', 'A', 10, 'AC')], 100)[1]], ['T2', 'T1'])

    def test_run31(self):
        self.assertEqual([r['team'] for r in sc.build_scoreboard([sub('T2', 'A', 10, 'AC'), sub('T1', 'A', 10, 'AC')], 100)[1]], ['T1', 'T2'])

    def test_run32(self):
        self.assertEqual(sc.build_scoreboard('x', 100), (False, 'Invalid submissions'))

    def test_run33(self):
        self.assertEqual(sc.build_scoreboard([], 100, None, 'guest'), (False, 'Invalid role'))

    def test_run34(self):
        self.assertEqual(sc.build_scoreboard([], -1), (False, 'Invalid current minute'))

    def test_run35(self):
        self.assertEqual(sc.build_scoreboard([], 10, 'x'), (False, 'Invalid freeze minute'))

    def test_run36(self):
        self.assertEqual(sc.build_scoreboard(['x'], 100), (False, 'Invalid submission'))

    def test_run37(self):
        self.assertEqual(sc.build_scoreboard([{'team': 'T1'}], 100), (False, 'Invalid submission'))

    def test_run38(self):
        self.assertEqual(sc.build_scoreboard([sub('', 'A', 1, 'AC')], 100), (False, 'Invalid submission'))

    def test_run39(self):
        self.assertEqual(sc.build_scoreboard([sub(5, 'A', 1, 'AC')], 100), (False, 'Invalid submission'))

    def test_run40(self):
        self.assertEqual(sc.build_scoreboard([sub('T1', ' ', 1, 'AC')], 100), (False, 'Invalid submission'))

    def test_run41(self):
        self.assertEqual(sc.build_scoreboard([sub('T1', 7, 1, 'AC')], 100), (False, 'Invalid submission'))

    def test_run42(self):
        self.assertEqual(sc.build_scoreboard([sub('T1', 'A', -1, 'AC')], 100), (False, 'Invalid submission'))

    def test_run43(self):
        self.assertEqual(sc.build_scoreboard([sub('T1', 'A', True, 'AC')], 100), (False, 'Invalid submission'))

    def test_run44(self):
        self.assertEqual(sc.build_scoreboard([sub('T1', 'A', 1, 'XX')], 100), (False, 'Invalid verdict'))