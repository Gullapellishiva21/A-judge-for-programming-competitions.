
import unittest

import sm1471.contestanalytics as an


def sub(sub_id, team, problem, minute, verdict):
    return {"id": sub_id, "team": team, "problem": problem, "minute": minute, "verdict": verdict}


class TestContestAnalyticsConcolic(unittest.TestCase):
    def test_run1(self):
        self.assertTrue(an._is_number(1))

    def test_run2(self):
        self.assertTrue(an._is_number(1.5))

    def test_run3(self):
        self.assertFalse(an._is_number('1'))

    def test_run4(self):
        self.assertFalse(an._is_number(True))

    def test_run5(self):
        self.assertEqual(an._rate(0, 0), 0.0)

    def test_run6(self):
        self.assertEqual(an._rate(1, 3), 33.33)

    def test_run7(self):
        self.assertEqual(an._rate(2, 2), 100.0)

    def test_run8(self):
        self.assertEqual(an.get_contest_analytics('x'), (False, 'Invalid submissions'))

    def test_run9(self):
        self.assertEqual(an.get_contest_analytics([]), (True, {'total_submissions': 0, 'accepted_submissions': 0, 'acceptance_rate': 0.0, 'teams': 0, 'verdicts': {}, 'problems': {}, 'easiest_problem': None, 'hardest_problem': None}))

    def test_run10(self):
        self.assertEqual(an.get_contest_analytics([sub(1, 'T1', 'A', 10, 'AC')]), (True, {'total_submissions': 1, 'accepted_submissions': 1, 'acceptance_rate': 100.0, 'teams': 1, 'verdicts': {'AC': 1}, 'problems': {'A': {'submissions': 1, 'accepted': 1, 'acceptance_rate': 100.0, 'first_solve_minute': 10, 'teams_solved': 1}}, 'easiest_problem': 'A', 'hardest_problem': 'A'}))

    def test_run11(self):
        self.assertEqual(an.get_contest_analytics([sub(1, 'T1', 'A', 10, 'WA')])[1]['problems']['A'], {'submissions': 1, 'accepted': 0, 'acceptance_rate': 0.0, 'first_solve_minute': None, 'teams_solved': 0})

    def test_run12(self):
        self.assertEqual(an.get_contest_analytics([sub(1, 'T1', 'A', 30, 'AC'), sub(2, 'T2', 'A', 10, 'AC')])[1]['problems']['A']['first_solve_minute'], 10)

    def test_run13(self):
        self.assertEqual(an.get_contest_analytics([sub(1, 'T1', 'A', 10, 'AC'), sub(2, 'T2', 'A', 30, 'AC')])[1]['problems']['A']['first_solve_minute'], 10)

    def test_run14(self):
        self.assertEqual(an.get_contest_analytics([sub(1, 'T1', 'A', 10, 'AC'), sub(2, 'T1', 'A', 20, 'AC')])[1]['problems']['A']['teams_solved'], 1)

    def test_run15(self):
        self.assertEqual(an.get_contest_analytics([sub(1, 'T1', 'A', 10, 'AC'), sub(2, 'T2', 'A', 20, 'AC')])[1]['problems']['A']['teams_solved'], 2)

    def test_run16(self):
        self.assertEqual(an.get_contest_analytics([sub(1, 'T1', 'A', 10, 'AC'), sub(2, 'T1', 'B', 20, 'WA')])[1]['easiest_problem'], 'A')

    def test_run17(self):
        self.assertEqual(an.get_contest_analytics([sub(1, 'T1', 'A', 10, 'AC'), sub(2, 'T1', 'B', 20, 'WA')])[1]['hardest_problem'], 'B')

    def test_run18(self):
        self.assertEqual(an.get_contest_analytics([sub(1, 'T1', 'B', 10, 'AC'), sub(2, 'T1', 'A', 20, 'AC')])[1]['hardest_problem'], 'A')

    def test_run19(self):
        self.assertEqual(an.get_contest_analytics([sub(1, 'T1', 'A', 10, 'WA'), sub(2, 'T1', 'B', 20, 'WA')])[1]['easiest_problem'], 'A')

    def test_run20(self):
        self.assertEqual(an.get_contest_analytics([sub(1, 'T1', 'A', 10, 'WA'), sub(2, 'T1', 'A', 20, 'AC')])[1]['verdicts'], {'AC': 1, 'WA': 1})

    def test_run21(self):
        self.assertEqual(an.get_contest_analytics([sub(1, 'T1', 'A', 2.5, 'AC')])[1]['problems']['A']['first_solve_minute'], 2.5)

    def test_run22(self):
        self.assertEqual(an.get_contest_analytics([sub(1, 'T1', 'A', 0, 'AC')])[1]['problems']['A']['first_solve_minute'], 0)

    def test_run23(self):
        self.assertEqual(an.get_contest_analytics([sub(1, 'T1', 'A', 10, 'AC'), sub(2, 'T1', 'A', 20, 'WA')])[1]['teams'], 1)

    def test_run24(self):
        self.assertEqual(an.get_contest_analytics([sub(1, 'T1', 'A', 10, 'AC'), sub(2, 'T2', 'A', 20, 'WA'), sub(3, 'T3', 'A', 30, 'WA')])[1]['acceptance_rate'], 33.33)

    def test_run25(self):
        self.assertEqual(an.get_contest_analytics(['x']), (False, 'Invalid submission'))

    def test_run26(self):
        self.assertEqual(an.get_contest_analytics([{'id': 1, 'team': 'T1'}]), (False, 'Invalid submission'))

    def test_run27(self):
        self.assertEqual(an.get_contest_analytics([sub(1, '', 'A', 1, 'AC')]), (False, 'Invalid submission'))

    def test_run28(self):
        self.assertEqual(an.get_contest_analytics([sub(1, 5, 'A', 1, 'AC')]), (False, 'Invalid submission'))

    def test_run29(self):
        self.assertEqual(an.get_contest_analytics([sub(1, 'T1', ' ', 1, 'AC')]), (False, 'Invalid submission'))

    def test_run30(self):
        self.assertEqual(an.get_contest_analytics([sub(1, 'T1', 7, 1, 'AC')]), (False, 'Invalid submission'))

    def test_run31(self):
        self.assertEqual(an.get_contest_analytics([sub(1, 'T1', 'A', -1, 'AC')]), (False, 'Invalid submission'))

    def test_run32(self):
        self.assertEqual(an.get_contest_analytics([sub(1, 'T1', 'A', True, 'AC')]), (False, 'Invalid submission'))

    def test_run33(self):
        self.assertEqual(an.get_contest_analytics([sub(1, 'T1', 'A', '1', 'AC')]), (False, 'Invalid submission'))

    def test_run34(self):
        self.assertEqual(an.get_contest_analytics([sub(1, 'T1', 'A', 1, ' ')]), (False, 'Invalid submission'))

    def test_run35(self):
        self.assertEqual(an.get_contest_analytics([sub(1, 'T1', 'A', 1, 5)]), (False, 'Invalid submission'))