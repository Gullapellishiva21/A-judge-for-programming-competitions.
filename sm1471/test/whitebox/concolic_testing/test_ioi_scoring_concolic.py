
import unittest

import sm1471.ioi_scoring as ioi

P = {"A": 100, "B": 50}


def sub(team, problem, points):
    return {"team": team, "problem": problem, "points": points}


class TestIoiScoringConcolic(unittest.TestCase):
    def test_run1(self):
        self.assertTrue(ioi._is_number(1))

    def test_run2(self):
        self.assertTrue(ioi._is_number(1.5))

    def test_run3(self):
        self.assertFalse(ioi._is_number('1'))

    def test_run4(self):
        self.assertFalse(ioi._is_number(True))

    def test_run5(self):
        self.assertEqual(ioi.score_submission(3, 4, 100), (True, 75.0))

    def test_run6(self):
        self.assertEqual(ioi.score_submission(3, 4, 0), (False, 'Invalid max points'))

    def test_run7(self):
        self.assertEqual(ioi.score_submission(3, 4, 'x'), (False, 'Invalid max points'))

    def test_run8(self):
        self.assertEqual(ioi.score_submission(3, 4, True), (False, 'Invalid max points'))

    def test_run9(self):
        self.assertEqual(ioi.score_submission(5, 4, 100), (False, 'Invalid passed'))

    def test_run10(self):
        self.assertEqual(ioi.score_submission(-1, 4, 100), (False, 'Invalid passed'))

    def test_run11(self):
        self.assertEqual(ioi.score_submission(3, 0, 100), (False, 'Invalid total'))

    def test_run12(self):
        self.assertEqual(ioi.score_submission(3, '4', 100), (False, 'Invalid total'))

    def test_run13(self):
        self.assertEqual(ioi.score_submission(3, True, 100), (False, 'Invalid total'))

    def test_run14(self):
        self.assertEqual(ioi.score_submission(True, 4, 100), (False, 'Invalid passed'))

    def test_run15(self):
        self.assertEqual(ioi.score_submission(3.0, 4, 100), (False, 'Invalid passed'))

    def test_run16(self):
        self.assertEqual(ioi.score_submission(1, 3, 10), (True, 3.33))

    def test_run17(self):
        self.assertEqual(ioi.score_submission(0, 4, 100), (True, 0.0))

    def test_run18(self):
        self.assertEqual(ioi.score_submission(4, 4, 100), (True, 100.0))

    def test_run19(self):
        self.assertEqual(ioi.calculate_ioi_scores(P, [sub('T1', 'A', 60)]), (True, [{'team': 'T1', 'total': 60, 'per_problem': {'A': 60}}]))

    def test_run20(self):
        self.assertEqual(ioi.calculate_ioi_scores(P, []), (True, []))

    def test_run21(self):
        self.assertEqual(ioi.calculate_ioi_scores(P, [sub('T1', 'A', 101)]), (False, 'Invalid points'))

    def test_run22(self):
        self.assertEqual(ioi.calculate_ioi_scores(P, [sub('T1', 'A', -1)]), (False, 'Invalid points'))

    def test_run23(self):
        self.assertEqual(ioi.calculate_ioi_scores(P, [sub('T1', 'A', 'x')]), (False, 'Invalid points'))

    def test_run24(self):
        self.assertEqual(ioi.calculate_ioi_scores(P, [sub('T1', 'A', True)]), (False, 'Invalid points'))

    def test_run25(self):
        self.assertEqual(ioi.calculate_ioi_scores(P, [sub('T1', 'Z', 5)]), (False, 'Unknown problem'))

    def test_run26(self):
        self.assertEqual(ioi.calculate_ioi_scores(P, [sub('', 'A', 5)]), (False, 'Invalid submission'))

    def test_run27(self):
        self.assertEqual(ioi.calculate_ioi_scores(P, [sub(5, 'A', 5)]), (False, 'Invalid submission'))

    def test_run28(self):
        self.assertEqual(ioi.calculate_ioi_scores(P, [{'team': 'T1', 'problem': 'A'}]), (False, 'Invalid submission'))

    def test_run29(self):
        self.assertEqual(ioi.calculate_ioi_scores(P, ['x']), (False, 'Invalid submission'))

    def test_run30(self):
        self.assertEqual(ioi.calculate_ioi_scores(P, 'x'), (False, 'Invalid submissions'))

    def test_run31(self):
        self.assertEqual(ioi.calculate_ioi_scores({'A': 0}, []), (False, 'Invalid problems'))

    def test_run32(self):
        self.assertEqual(ioi.calculate_ioi_scores({'A': 'x'}, []), (False, 'Invalid problems'))

    def test_run33(self):
        self.assertEqual(ioi.calculate_ioi_scores({' ': 10}, []), (False, 'Invalid problems'))

    def test_run34(self):
        self.assertEqual(ioi.calculate_ioi_scores({1: 10}, []), (False, 'Invalid problems'))

    def test_run35(self):
        self.assertEqual(ioi.calculate_ioi_scores({}, []), (False, 'Invalid problems'))

    def test_run36(self):
        self.assertEqual(ioi.calculate_ioi_scores('x', []), (False, 'Invalid problems'))

    def test_run37(self):
        self.assertEqual(ioi.calculate_ioi_scores(P, [sub('T1', 'A', 60), sub('T1', 'A', 80)])[1][0]['per_problem'], {'A': 80})

    def test_run38(self):
        self.assertEqual(ioi.calculate_ioi_scores(P, [sub('T1', 'A', 80), sub('T1', 'A', 60)])[1][0]['per_problem'], {'A': 80})

    def test_run39(self):
        self.assertEqual(ioi.calculate_ioi_scores(P, [sub('T1', 'A', 60), sub('T1', 'B', 30)])[1][0]['total'], 90)

    def test_run40(self):
        self.assertEqual([r['team'] for r in ioi.calculate_ioi_scores(P, [sub('T1', 'A', 60), sub('T2', 'A', 90)])[1]], ['T2', 'T1'])

    def test_run41(self):
        self.assertEqual([r['team'] for r in ioi.calculate_ioi_scores(P, [sub('T2', 'A', 60), sub('T1', 'A', 60)])[1]], ['T1', 'T2'])

    def test_run42(self):
        self.assertEqual(ioi.calculate_ioi_scores(P, [sub('T1', 'A', 100)])[0], True)