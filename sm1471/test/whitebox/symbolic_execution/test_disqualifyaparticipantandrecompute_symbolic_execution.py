# White-box testing, technique: symbolic execution and concolic testing
# Tool: unittest (coverage.py for coverage). Function under test: disqualify_participant, recompute_rankings in disqualifyaparticipantandrecompute.py
# Each test states its input and expected result; run to see the actual result.

import unittest
from sm1471.disqualifyaparticipantandrecompute import disqualify_participant, recompute_rankings, _check_standings, _check_disqualified, _is_text, _is_number, MAX_REASON_LENGTH


def row(team="red", solved=3, penalty=120):
    return {"team": team, "solved": solved, "penalty": penalty}


def dq(team="red", reason="cheating"):
    return {"team": team, "reason": reason}


def rk(rank, team, solved, penalty):
    return {"rank": rank, "team": team, "solved": solved, "penalty": penalty}


def table():
    return [row("red", 3, 100), row("blue", 3, 100), row("green", 2, 50)]


def ok(result):
    assert result[0] is True, result
    return result[1]


DEFAULT = object()


def dis(standings=DEFAULT, disqualified=DEFAULT, team="red", reason="cheating"):
    return disqualify_participant(table() if standings is DEFAULT else standings, [] if disqualified is DEFAULT else disqualified, team, reason)


def rec(standings=DEFAULT, disqualified=DEFAULT):
    return recompute_rankings(table() if standings is DEFAULT else standings, [] if disqualified is DEFAULT else disqualified)


class TestSymbolicExecution(unittest.TestCase):
    def test_path_rec_r1_standings_invalid(self):
        self.assertEqual(rec('x'), (False, 'Invalid standings'))

    def test_path_rec_r2_duplicate_team(self):
        self.assertEqual(rec([row('a'), row('a')]), (False, 'Duplicate team'))

    def test_path_rec_r3_disqualified_invalid(self):
        self.assertEqual(rec(disqualified=[1]), (False, 'Invalid disqualified list'))

    def test_path_rec_r4_no_removal_distinct_ranks(self):
        self.assertEqual(rec([row('a', 2, 1), row('b', 1, 1)]), (True, [rk(1, 'a', 2, 1), rk(2, 'b', 1, 1)]))

    def test_path_rec_r5_tie_shares_rank(self):
        self.assertEqual(rec([row('a', 2, 1), row('b', 2, 1), row('c', 1, 1)]), (True, [rk(1, 'a', 2, 1), rk(1, 'b', 2, 1), rk(3, 'c', 1, 1)]))

    def test_path_rec_r6_removal(self):
        self.assertEqual(rec([row('a', 2, 1), row('b', 1, 1)], [dq('a')]), (True, [rk(1, 'b', 1, 1)]))

    def test_path_chk_k1_standings_not_list(self):
        self.assertEqual(_check_standings('x'), 'Invalid standings')

    def test_path_chk_k2_row_invalid_keys(self):
        self.assertEqual(_check_standings([{'team': 'a'}]), 'Invalid standings')

    def test_path_chk_k3_team_invalid(self):
        self.assertEqual(_check_standings([row(team=3)]), 'Invalid standings')

    def test_path_chk_k4_solved_invalid(self):
        self.assertEqual(_check_standings([row(solved=-3)]), 'Invalid standings')

    def test_path_chk_k5_penalty_invalid(self):
        self.assertEqual(_check_standings([row(penalty=-3)]), 'Invalid standings')

    def test_path_chk_k6_duplicate(self):
        self.assertEqual(_check_standings([row('a'), row('A')]), 'Duplicate team')

    def test_path_chk_k7_valid(self):
        self.assertIsNone(_check_standings([row('a'), row('b')]))

    def test_path_dis_d1_standings_invalid(self):
        self.assertEqual(dis('x'), (False, 'Invalid standings'))

    def test_path_dis_d2_disqualified_invalid(self):
        self.assertEqual(dis(disqualified='x'), (False, 'Invalid disqualified list'))

    def test_path_dis_d3_team_invalid(self):
        self.assertEqual(dis(team=0), (False, 'Invalid team'))

    def test_path_dis_d4_reason_invalid(self):
        self.assertEqual(dis(reason=0), (False, 'Invalid reason'))

    def test_path_dis_d5_reason_too_long(self):
        self.assertEqual(dis(reason='x' * 201), (False, 'Reason too long'))

    def test_path_dis_d6_team_not_found(self):
        self.assertEqual(dis(team='nobody'), (False, 'Team not found'))

    def test_path_dis_d7_already_disqualified(self):
        self.assertEqual(dis(disqualified=[dq('red')], team='red'), (False, 'Already disqualified'))

    def test_path_dis_d8_success(self):
        self.assertEqual(dis([row('a', 2, 1), row('b', 1, 1)], [], 'a', 'late'), (True, {'disqualified': [dq('a', 'late')], 'rankings': [rk(1, 'b', 1, 1)]}))

    def test_concolic_run_1_reason_200_then_201(self):
        self.assertTrue(dis(reason='x' * 200)[0])
        self.assertFalse(dis(reason='x' * 201)[0])

    def test_concolic_run_2_team_found_then_missing(self):
        self.assertTrue(dis(team='red')[0])
        self.assertFalse(dis(team='cyan')[0])

    def test_concolic_run_3_not_disqualified_then_disqualified(self):
        self.assertTrue(dis(disqualified=[], team='red')[0])
        self.assertFalse(dis(disqualified=[dq('red')], team='red')[0])

    def test_concolic_run_4_penalty_equal_then_not(self):
        first = ok(rec([row('a', 2, 5), row('b', 2, 5)]))
        self.assertEqual(first[1]['rank'], 1)
        second = ok(rec([row('a', 2, 5), row('b', 2, 6)]))
        self.assertEqual(second[1]['rank'], 2)

    def test_concolic_run_5_solved_equal_then_not(self):
        first = ok(rec([row('a', 2, 5), row('b', 2, 5)]))
        self.assertEqual(first[1]['rank'], 1)
        second = ok(rec([row('a', 3, 5), row('b', 2, 5)]))
        self.assertEqual(second[1]['rank'], 2)

