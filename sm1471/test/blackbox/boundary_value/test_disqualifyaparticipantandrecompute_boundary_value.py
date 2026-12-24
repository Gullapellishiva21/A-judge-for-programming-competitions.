# Black-box testing, technique: boundary value analysis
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


class TestBoundaryValue(unittest.TestCase):
    def test_bv_reason_length_1(self):
        self.assertTrue(dis(reason='r' * 1)[0])

    def test_bv_reason_length_199(self):
        self.assertTrue(dis(reason='r' * 199)[0])

    def test_bv_reason_length_200(self):
        self.assertTrue(dis(reason='r' * 200)[0])

    def test_bv_reason_length_201(self):
        self.assertEqual(dis(reason='r' * 201), (False, 'Reason too long'))

    def test_bv_reason_length_500(self):
        self.assertEqual(dis(reason='r' * 500), (False, 'Reason too long'))

    def test_bv_reason_200_padded_with_spaces(self):
        self.assertTrue(dis(reason=' ' + 'r' * 200 + ' ')[0])

    def test_bv_reason_201_padded_with_spaces(self):
        self.assertEqual(dis(reason=' ' + 'r' * 201 + ' '), (False, 'Reason too long'))

    def test_bv_reason_one_space(self):
        self.assertEqual(dis(reason=' '), (False, 'Invalid reason'))

    def test_bv_max_reason_constant(self):
        self.assertEqual(MAX_REASON_LENGTH, 200)

    def test_bv_solved_zero(self):
        self.assertTrue(rec([row(solved=0)])[0])

    def test_bv_solved_one(self):
        self.assertTrue(rec([row(solved=1)])[0])

    def test_bv_solved_minus_one(self):
        self.assertEqual(rec([row(solved=-1)]), (False, 'Invalid standings'))

    def test_bv_penalty_zero(self):
        self.assertTrue(rec([row(penalty=0)])[0])

    def test_bv_penalty_zero_point_five(self):
        self.assertTrue(rec([row(penalty=0.5)])[0])

    def test_bv_penalty_minus_tiny(self):
        self.assertEqual(rec([row(penalty=-0.001)]), (False, 'Invalid standings'))

    def test_bv_penalty_minus_one(self):
        self.assertEqual(rec([row(penalty=-1)]), (False, 'Invalid standings'))

    def test_bv_standings_empty(self):
        self.assertEqual(rec([]), (True, []))

    def test_bv_standings_one_team(self):
        self.assertEqual(rec([row('a', 1, 1)]), (True, [rk(1, 'a', 1, 1)]))

    def test_bv_standings_two_teams(self):
        self.assertEqual(len(ok(rec([row('a'), row('b')]))), 2)

    def test_bv_tie_penalty_equal(self):
        result = ok(rec([row('a', 2, 10), row('b', 2, 10)]))
        self.assertEqual([r['rank'] for r in result], [1, 1])

    def test_bv_tie_penalty_one_apart(self):
        result = ok(rec([row('a', 2, 10), row('b', 2, 11)]))
        self.assertEqual([r['rank'] for r in result], [1, 2])

    def test_bv_tie_solved_one_apart_same_penalty(self):
        result = ok(rec([row('a', 2, 10), row('b', 3, 10)]))
        self.assertEqual([r['team'] for r in result], ['b', 'a'])
        self.assertEqual([r['rank'] for r in result], [1, 2])

    def test_bv_three_way_tie_then_next_rank_is_four(self):
        result = ok(rec([row('a', 2, 5), row('b', 2, 5), row('c', 2, 5), row('d', 1, 5)]))
        self.assertEqual([r['rank'] for r in result], [1, 1, 1, 4])

    def test_bv_disqualify_only_team(self):
        result = ok(dis([row('a')], [], 'a'))
        self.assertEqual(result['rankings'], [])

    def test_bv_disqualify_first_of_two(self):
        result = ok(dis([row('a', 3, 1), row('b', 1, 1)], [], 'a'))
        self.assertEqual(result['rankings'], [rk(1, 'b', 1, 1)])

    def test_bv_disqualify_last_of_two(self):
        result = ok(dis([row('a', 3, 1), row('b', 1, 1)], [], 'b'))
        self.assertEqual(result['rankings'], [rk(1, 'a', 3, 1)])

    def test_bv_disqualified_list_empty(self):
        self.assertTrue(dis(disqualified=[])[0])

    def test_bv_disqualified_list_one_item(self):
        self.assertEqual(ok(dis(disqualified=[dq('green')], team='red'))['rankings'], [rk(1, 'blue', 3, 100)])

    def test_bv_team_name_one_char(self):
        self.assertTrue(dis([row('a')], [], 'a')[0])

    def test_bv_team_name_one_space(self):
        self.assertEqual(dis(team=' '), (False, 'Invalid team'))

    def test_bv_disqualified_last_item_bad(self):
        self.assertEqual(rec(disqualified=[dq('a'), 5]), (False, 'Invalid disqualified list'))

    def test_bv_standings_last_row_bad(self):
        self.assertEqual(rec([row('a'), row('b'), 5]), (False, 'Invalid standings'))

    def test_bv_standings_not_list_boundary(self):
        self.assertEqual(rec(()), (False, 'Invalid standings'))

    def test_bv_standings_row_missing_key_boundary(self):
        self.assertEqual(rec([{'team': 'a', 'solved': 1}]), (False, 'Invalid standings'))

    def test_bv_standings_row_team_empty_boundary(self):
        self.assertEqual(rec([row(team='')]), (False, 'Invalid standings'))

    def test_bv_standings_row_penalty_minus_boundary(self):
        self.assertEqual(rec([row(penalty=-0.0001)]), (False, 'Invalid standings'))

    def test_bv_disqualified_item_not_dict_boundary(self):
        self.assertEqual(rec(disqualified=[5]), (False, 'Invalid disqualified list'))

    def test_bv_disqualified_not_list_boundary(self):
        self.assertEqual(rec(disqualified=()), (False, 'Invalid disqualified list'))

    def test_bv_disqualify_standings_error_boundary(self):
        self.assertEqual(dis(standings=()), (False, 'Invalid standings'))

    def test_bv_disqualify_list_error_boundary(self):
        self.assertEqual(dis(disqualified=()), (False, 'Invalid disqualified list'))

    def test_bv_disqualify_team_missing_boundary(self):
        self.assertEqual(dis(team='redd'), (False, 'Team not found'))

    def test_bv_disqualify_already_boundary(self):
        self.assertEqual(dis(disqualified=[dq('red')], team='red'), (False, 'Already disqualified'))

    def test_bv_standings_last_row_duplicate(self):
        self.assertEqual(rec([row('a'), row('b'), row('A')]), (False, 'Duplicate team'))

