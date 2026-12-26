
import unittest

import sm1471.disqualifyaparticipantandrecompute as dq


def row(team, solved, penalty):
    return {"team": team, "solved": solved, "penalty": penalty}


def dq_item(team, reason):
    return {"team": team, "reason": reason}


def rk(rank, team, solved, penalty):
    return {"rank": rank, "team": team, "solved": solved, "penalty": penalty}


class TestDisqualifyConcolic(unittest.TestCase):
    def test_run1(self):
        self.assertTrue(dq._is_text('a'))

    def test_run2(self):
        self.assertFalse(dq._is_text(5))

    def test_run3(self):
        self.assertFalse(dq._is_text(' '))

    def test_run4(self):
        self.assertTrue(dq._is_number(0))

    def test_run5(self):
        self.assertTrue(dq._is_number(2.5))

    def test_run6(self):
        self.assertFalse(dq._is_number(True))

    def test_run7(self):
        self.assertFalse(dq._is_number('1'))

    def test_run8(self):
        self.assertFalse(dq._is_number(-1))

    def test_run9(self):
        self.assertEqual(dq._check_standings([]), None)

    def test_run10(self):
        self.assertEqual(dq._check_standings([row('T1', 1, 10)]), None)

    def test_run11(self):
        self.assertEqual(dq._check_standings('x'), 'Invalid standings')

    def test_run12(self):
        self.assertEqual(dq._check_standings(['x']), 'Invalid standings')

    def test_run13(self):
        self.assertEqual(dq._check_standings([{'team': 'T1', 'solved': 1}]), 'Invalid standings')

    def test_run14(self):
        self.assertEqual(dq._check_standings([row(' ', 1, 10)]), 'Invalid standings')

    def test_run15(self):
        self.assertEqual(dq._check_standings([row('T1', 1.5, 10)]), 'Invalid standings')

    def test_run16(self):
        self.assertEqual(dq._check_standings([row('T1', True, 10)]), 'Invalid standings')

    def test_run17(self):
        self.assertEqual(dq._check_standings([row('T1', -1, 10)]), 'Invalid standings')

    def test_run18(self):
        self.assertEqual(dq._check_standings([row('T1', 1, -5)]), 'Invalid standings')

    def test_run19(self):
        self.assertEqual(dq._check_standings([row('T1', 1, 10), row(' t1 ', 2, 5)]), 'Duplicate team')

    def test_run20(self):
        self.assertTrue(dq._check_disqualified([]))

    def test_run21(self):
        self.assertTrue(dq._check_disqualified([dq_item('T1', 'cheat')]))

    def test_run22(self):
        self.assertFalse(dq._check_disqualified('x'))

    def test_run23(self):
        self.assertFalse(dq._check_disqualified(['x']))

    def test_run24(self):
        self.assertFalse(dq._check_disqualified([dq_item(' ', 'cheat')]))

    def test_run25(self):
        self.assertFalse(dq._check_disqualified([dq_item('T1', ' ')]))

    def test_run26(self):
        self.assertEqual(dq.recompute_rankings('x', []), (False, 'Invalid standings'))

    def test_run27(self):
        self.assertEqual(dq.recompute_rankings([row('T1', 1, 10), row('t1', 1, 10)], []), (False, 'Duplicate team'))

    def test_run28(self):
        self.assertEqual(dq.recompute_rankings([row('T1', 1, 10)], 'x'), (False, 'Invalid disqualified list'))

    def test_run29(self):
        self.assertEqual(dq.recompute_rankings([], []), (True, []))

    def test_run30(self):
        self.assertEqual(dq.recompute_rankings([row('T1', 1, 10), row('T2', 3, 50)], []), (True, [rk(1, 'T2', 3, 50), rk(2, 'T1', 1, 10)]))

    def test_run31(self):
        self.assertEqual(dq.recompute_rankings([row('T1', 2, 50), row('T2', 2, 20)], []), (True, [rk(1, 'T2', 2, 20), rk(2, 'T1', 2, 50)]))

    def test_run32(self):
        self.assertEqual(dq.recompute_rankings([row('B', 2, 20), row('A', 2, 20), row('C', 1, 5)], []), (True, [rk(1, 'A', 2, 20), rk(1, 'B', 2, 20), rk(3, 'C', 1, 5)]))

    def test_run33(self):
        self.assertEqual(dq.recompute_rankings([row('T1', 3, 10), row('T2', 2, 10)], [dq_item(' t1 ', 'cheat')]), (True, [rk(1, 'T2', 2, 10)]))

    def test_run34(self):
        self.assertEqual(dq.recompute_rankings([row(' T1 ', 1, 10)], []), (True, [rk(1, 'T1', 1, 10)]))

    def test_run35(self):
        self.assertEqual(dq.recompute_rankings([row('T1', 1, 2.5)], []), (True, [rk(1, 'T1', 1, 2.5)]))

    def test_run36(self):
        self.assertEqual(dq.disqualify_participant('x', [], 'T1', 'r'), (False, 'Invalid standings'))

    def test_run37(self):
        self.assertEqual(dq.disqualify_participant([row('T1', 1, 10)], 'x', 'T1', 'r'), (False, 'Invalid disqualified list'))

    def test_run38(self):
        self.assertEqual(dq.disqualify_participant([row('T1', 1, 10)], [], ' ', 'r'), (False, 'Invalid team'))

    def test_run39(self):
        self.assertEqual(dq.disqualify_participant([row('T1', 1, 10)], [], 'T1', ' '), (False, 'Invalid reason'))

    def test_run40(self):
        self.assertEqual(dq.disqualify_participant([row('T1', 1, 10)], [], 'T1', 'r' * 201), (False, 'Reason too long'))

    def test_run41(self):
        self.assertEqual(dq.disqualify_participant([row('T1', 1, 10)], [], 'T9', 'r'), (False, 'Team not found'))

    def test_run42(self):
        self.assertEqual(dq.disqualify_participant([row('T1', 1, 10)], [dq_item('t1', 'x')], ' T1 ', 'r'), (False, 'Already disqualified'))

    def test_run43(self):
        self.assertTrue(dq.disqualify_participant([row('T1', 1, 10)], [], 'T1', 'r' * 200)[0])

    def test_run44(self):
        self.assertEqual(dq.disqualify_participant([row('T1', 3, 10), row('T2', 2, 10)], [], ' t1 ', ' cheat '), (True, {'disqualified': [dq_item('T1', 'cheat')], 'rankings': [rk(1, 'T2', 2, 10)]}))

    def test_run45(self):
        self.assertEqual(dq.disqualify_participant([row('T1', 3, 10), row('T2', 2, 10), row('T3', 1, 5)], [dq_item('T3', 'x')], 'T1', 'cheat')[1]['rankings'], [rk(1, 'T2', 2, 10)])

    def test_run46(self):
        self.assertEqual(dq.disqualify_participant([row('T1', 3, 10), row('T2', 2, 10), row('T3', 1, 5)], [dq_item('T3', 'x')], 'T1', 'cheat')[1]['disqualified'], [dq_item('T3', 'x'), dq_item('T1', 'cheat')])