# Black-box testing, technique: category partition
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


class TestCategoryPartition(unittest.TestCase):
    def test_cp_rec_standings_none(self):
        self.assertEqual(rec(None), (False, 'Invalid standings'))

    def test_cp_dis_standings_none(self):
        self.assertEqual(dis(None), (False, 'Invalid standings'))

    def test_cp_rec_disqualified_none(self):
        self.assertEqual(rec(disqualified=None), (False, 'Invalid disqualified list'))

    def test_cp_dis_disqualified_none(self):
        self.assertEqual(dis(disqualified=None), (False, 'Invalid disqualified list'))

    def test_cp_rec_standings_string(self):
        self.assertEqual(rec('abc'), (False, 'Invalid standings'))

    def test_cp_dis_standings_string(self):
        self.assertEqual(dis('abc'), (False, 'Invalid standings'))

    def test_cp_rec_disqualified_string(self):
        self.assertEqual(rec(disqualified='abc'), (False, 'Invalid disqualified list'))

    def test_cp_dis_disqualified_string(self):
        self.assertEqual(dis(disqualified='abc'), (False, 'Invalid disqualified list'))

    def test_cp_rec_standings_dict(self):
        self.assertEqual(rec({}), (False, 'Invalid standings'))

    def test_cp_dis_standings_dict(self):
        self.assertEqual(dis({}), (False, 'Invalid standings'))

    def test_cp_rec_disqualified_dict(self):
        self.assertEqual(rec(disqualified={}), (False, 'Invalid disqualified list'))

    def test_cp_dis_disqualified_dict(self):
        self.assertEqual(dis(disqualified={}), (False, 'Invalid disqualified list'))

    def test_cp_rec_standings_tuple(self):
        self.assertEqual(rec(()), (False, 'Invalid standings'))

    def test_cp_dis_standings_tuple(self):
        self.assertEqual(dis(()), (False, 'Invalid standings'))

    def test_cp_rec_disqualified_tuple(self):
        self.assertEqual(rec(disqualified=()), (False, 'Invalid disqualified list'))

    def test_cp_dis_disqualified_tuple(self):
        self.assertEqual(dis(disqualified=()), (False, 'Invalid disqualified list'))

    def test_cp_rec_standings_int(self):
        self.assertEqual(rec(5), (False, 'Invalid standings'))

    def test_cp_dis_standings_int(self):
        self.assertEqual(dis(5), (False, 'Invalid standings'))

    def test_cp_rec_disqualified_int(self):
        self.assertEqual(rec(disqualified=5), (False, 'Invalid disqualified list'))

    def test_cp_dis_disqualified_int(self):
        self.assertEqual(dis(disqualified=5), (False, 'Invalid disqualified list'))

    def test_cp_row_not_dict(self):
        self.assertEqual(rec(['red']), (False, 'Invalid standings'))

    def test_cp_row_missing_team(self):
        self.assertEqual(rec([{'solved': 1, 'penalty': 1}]), (False, 'Invalid standings'))

    def test_cp_row_missing_solved(self):
        self.assertEqual(rec([{'team': 'a', 'penalty': 1}]), (False, 'Invalid standings'))

    def test_cp_row_missing_penalty(self):
        self.assertEqual(rec([{'team': 'a', 'solved': 1}]), (False, 'Invalid standings'))

    def test_cp_row_empty_dict(self):
        self.assertEqual(rec([{}]), (False, 'Invalid standings'))

    def test_cp_row_none_row(self):
        self.assertEqual(rec([None]), (False, 'Invalid standings'))

    def test_cp_row_team_none(self):
        self.assertEqual(rec([row(team=None)]), (False, 'Invalid standings'))

    def test_cp_team_arg_none(self):
        self.assertEqual(dis(team=None), (False, 'Invalid team'))

    def test_cp_reason_arg_none(self):
        self.assertEqual(dis(reason=None), (False, 'Invalid reason'))

    def test_cp_row_team_empty(self):
        self.assertEqual(rec([row(team='')]), (False, 'Invalid standings'))

    def test_cp_team_arg_empty(self):
        self.assertEqual(dis(team=''), (False, 'Invalid team'))

    def test_cp_reason_arg_empty(self):
        self.assertEqual(dis(reason=''), (False, 'Invalid reason'))

    def test_cp_row_team_blank(self):
        self.assertEqual(rec([row(team='  ')]), (False, 'Invalid standings'))

    def test_cp_team_arg_blank(self):
        self.assertEqual(dis(team='  '), (False, 'Invalid team'))

    def test_cp_reason_arg_blank(self):
        self.assertEqual(dis(reason='  '), (False, 'Invalid reason'))

    def test_cp_row_team_int(self):
        self.assertEqual(rec([row(team=5)]), (False, 'Invalid standings'))

    def test_cp_team_arg_int(self):
        self.assertEqual(dis(team=5), (False, 'Invalid team'))

    def test_cp_reason_arg_int(self):
        self.assertEqual(dis(reason=5), (False, 'Invalid reason'))

    def test_cp_row_team_list(self):
        self.assertEqual(rec([row(team=['a'])]), (False, 'Invalid standings'))

    def test_cp_team_arg_list(self):
        self.assertEqual(dis(team=['a']), (False, 'Invalid team'))

    def test_cp_reason_arg_list(self):
        self.assertEqual(dis(reason=['a']), (False, 'Invalid reason'))

    def test_cp_row_solved_negative(self):
        self.assertEqual(rec([row(solved=-1)]), (False, 'Invalid standings'))

    def test_cp_row_solved_float(self):
        self.assertEqual(rec([row(solved=1.5)]), (False, 'Invalid standings'))

    def test_cp_row_solved_true(self):
        self.assertEqual(rec([row(solved=True)]), (False, 'Invalid standings'))

    def test_cp_row_solved_string(self):
        self.assertEqual(rec([row(solved='3')]), (False, 'Invalid standings'))

    def test_cp_row_solved_none(self):
        self.assertEqual(rec([row(solved=None)]), (False, 'Invalid standings'))

    def test_cp_row_penalty_negative(self):
        self.assertEqual(rec([row(penalty=-1)]), (False, 'Invalid standings'))

    def test_cp_row_penalty_true(self):
        self.assertEqual(rec([row(penalty=True)]), (False, 'Invalid standings'))

    def test_cp_row_penalty_string(self):
        self.assertEqual(rec([row(penalty='9')]), (False, 'Invalid standings'))

    def test_cp_row_penalty_none(self):
        self.assertEqual(rec([row(penalty=None)]), (False, 'Invalid standings'))

    def test_cp_row_penalty_list(self):
        self.assertEqual(rec([row(penalty=[1])]), (False, 'Invalid standings'))

    def test_cp_duplicate_team_same(self):
        self.assertEqual(rec([row('a'), row('a')]), (False, 'Duplicate team'))

    def test_cp_duplicate_team_case(self):
        self.assertEqual(rec([row('a'), row('A')]), (False, 'Duplicate team'))

    def test_cp_duplicate_team_padded(self):
        self.assertEqual(rec([row('a'), row(' a ')]), (False, 'Duplicate team'))

    def test_cp_disqualified_item_not_dict(self):
        self.assertEqual(rec(disqualified=['red']), (False, 'Invalid disqualified list'))

    def test_cp_disqualified_item_empty_dict(self):
        self.assertEqual(rec(disqualified=[{}]), (False, 'Invalid disqualified list'))

    def test_cp_disqualified_item_missing_reason(self):
        self.assertEqual(rec(disqualified=[{'team': 'a'}]), (False, 'Invalid disqualified list'))

    def test_cp_disqualified_item_missing_team(self):
        self.assertEqual(rec(disqualified=[{'reason': 'x'}]), (False, 'Invalid disqualified list'))

    def test_cp_disqualified_item_blank_reason(self):
        self.assertEqual(rec(disqualified=[dq('a', ' ')]), (False, 'Invalid disqualified list'))

    def test_cp_disqualified_item_blank_team(self):
        self.assertEqual(rec(disqualified=[dq(' ', 'x')]), (False, 'Invalid disqualified list'))

    def test_cp_disqualified_item_int_team(self):
        self.assertEqual(rec(disqualified=[dq(5, 'x')]), (False, 'Invalid disqualified list'))

    def test_cp_disqualified_item_int_reason(self):
        self.assertEqual(rec(disqualified=[dq('a', 5)]), (False, 'Invalid disqualified list'))

    def test_cp_rec_ties_share_rank(self):
        self.assertEqual(rec(), (True, [rk(1, 'blue', 3, 100), rk(1, 'red', 3, 100), rk(3, 'green', 2, 50)]))

    def test_cp_rec_sorted_by_solved(self):
        result = ok(rec([row('a', 1, 0), row('b', 4, 0), row('c', 2, 0)]))
        self.assertEqual([r['team'] for r in result], ['b', 'c', 'a'])

    def test_cp_rec_sorted_by_penalty(self):
        result = ok(rec([row('a', 2, 90), row('b', 2, 10), row('c', 2, 50)]))
        self.assertEqual([r['team'] for r in result], ['b', 'c', 'a'])

    def test_cp_rec_sorted_by_name_when_tied(self):
        result = ok(rec([row('Zed', 1, 5), row('amy', 1, 5)]))
        self.assertEqual([r['team'] for r in result], ['amy', 'Zed'])

    def test_cp_rec_empty_standings(self):
        self.assertEqual(rec([]), (True, []))

    def test_cp_rec_removes_disqualified(self):
        result = ok(rec(disqualified=[dq('red')]))
        self.assertEqual(result, [rk(1, 'blue', 3, 100), rk(2, 'green', 2, 50)])

    def test_cp_rec_removes_case_insensitive(self):
        result = ok(rec(disqualified=[dq('RED')]))
        self.assertEqual([r['team'] for r in result], ['blue', 'green'])

    def test_cp_rec_all_disqualified(self):
        self.assertEqual(rec([row('a')], [dq('a')]), (True, []))

    def test_cp_rec_disqualified_name_not_in_standings(self):
        self.assertEqual(len(ok(rec(disqualified=[dq('nobody')]))), 3)

    def test_cp_rec_float_penalty(self):
        result = ok(rec([row('a', 1, 2.5), row('b', 1, 2.25)]))
        self.assertEqual(result[0]['team'], 'b')

    def test_cp_rec_strips_team_names(self):
        self.assertEqual(ok(rec([row(' a ', 1, 1)]))[0]['team'], 'a')

    def test_cp_rec_does_not_change_input(self):
        data = table()
        rec(data)
        self.assertEqual(data, table())

    def test_cp_dis_success(self):
        result = ok(dis())
        self.assertEqual(result['disqualified'], [dq('red', 'cheating')])
        self.assertEqual(result['rankings'], [rk(1, 'blue', 3, 100), rk(2, 'green', 2, 50)])

    def test_cp_dis_team_case_insensitive(self):
        self.assertEqual(ok(dis(team='RED'))['disqualified'], [dq('red', 'cheating')])

    def test_cp_dis_team_padded(self):
        self.assertEqual(ok(dis(team='  red '))['disqualified'], [dq('red', 'cheating')])

    def test_cp_dis_reason_stripped(self):
        self.assertEqual(ok(dis(reason='  plagiarism  '))['disqualified'][0]['reason'], 'plagiarism')

    def test_cp_dis_team_not_found(self):
        self.assertEqual(dis(team='nobody'), (False, 'Team not found'))

    def test_cp_dis_empty_standings(self):
        self.assertEqual(dis([]), (False, 'Team not found'))

    def test_cp_dis_already_disqualified(self):
        self.assertEqual(dis(disqualified=[dq('red')]), (False, 'Already disqualified'))

    def test_cp_dis_already_disqualified_case(self):
        self.assertEqual(dis(disqualified=[dq('RED')]), (False, 'Already disqualified'))

    def test_cp_dis_reason_too_long(self):
        self.assertEqual(dis(reason='x' * 201), (False, 'Reason too long'))

    def test_cp_dis_second_team_appended(self):
        first = ok(dis())
        second = ok(dis(disqualified=first['disqualified'], team='blue', reason='late'))
        self.assertEqual([d['team'] for d in second['disqualified']], ['red', 'blue'])
        self.assertEqual(second['rankings'], [rk(1, 'green', 2, 50)])

    def test_cp_dis_leaves_inputs_alone(self):
        data = table()
        removed = [dq('green')]
        dis(data, removed)
        self.assertEqual((data, removed), (table(), [dq('green')]))

    def test_cp_dis_ranks_recomputed_after_tie_breaks(self):
        result = ok(dis([row('a', 3, 10), row('b', 3, 10), row('c', 3, 10)], [], 'a'))
        self.assertEqual(result['rankings'], [rk(1, 'b', 3, 10), rk(1, 'c', 3, 10)])

    def test_cp_dis_order_of_checks_standings_first(self):
        self.assertEqual(dis(None, None, None, None), (False, 'Invalid standings'))

    def test_cp_dis_order_of_checks_list_second(self):
        self.assertEqual(dis(table(), 'x', None, None), (False, 'Invalid disqualified list'))

    def test_cp_dis_order_of_checks_team_third(self):
        self.assertEqual(dis(table(), [], None, None), (False, 'Invalid team'))

