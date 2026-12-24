# White-box testing, technique: condition coverage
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


class TestConditionCoverage(unittest.TestCase):
    def test_cc_is_text_not_str(self):
        self.assertFalse(_is_text(5))

    def test_cc_is_text_str_blank(self):
        self.assertFalse(_is_text(' '))

    def test_cc_is_text_str_text(self):
        self.assertTrue(_is_text('x'))

    def test_cc_is_number_not_number(self):
        self.assertFalse(_is_number('1'))

    def test_cc_is_number_bool(self):
        self.assertFalse(_is_number(True))

    def test_cc_is_number_negative(self):
        self.assertFalse(_is_number(-0.5))

    def test_cc_is_number_int(self):
        self.assertTrue(_is_number(2))

    def test_cc_is_number_float(self):
        self.assertTrue(_is_number(2.5))

    def test_cc_row_not_dict_true(self):
        self.assertEqual(_check_standings([1]), 'Invalid standings')

    def test_cc_row_missing_key_true(self):
        self.assertEqual(_check_standings([{'team': 'a', 'solved': 1}]), 'Invalid standings')

    def test_cc_row_both_false(self):
        self.assertIsNone(_check_standings([row()]))

    def test_cc_solved_not_int_true(self):
        self.assertEqual(_check_standings([row(solved='a')]), 'Invalid standings')

    def test_cc_solved_bool_true(self):
        self.assertEqual(_check_standings([row(solved=True)]), 'Invalid standings')

    def test_cc_solved_negative_true(self):
        self.assertEqual(_check_standings([row(solved=-2)]), 'Invalid standings')

    def test_cc_solved_all_false(self):
        self.assertIsNone(_check_standings([row(solved=2)]))

    def test_cc_disqualified_item_not_dict_true(self):
        self.assertFalse(_check_disqualified([1]))

    def test_cc_disqualified_team_not_text_true(self):
        self.assertFalse(_check_disqualified([{'team': 1, 'reason': 'x'}]))

    def test_cc_disqualified_reason_not_text_true(self):
        self.assertFalse(_check_disqualified([{'team': 'a', 'reason': 1}]))

    def test_cc_disqualified_missing_team_key(self):
        self.assertFalse(_check_disqualified([{'reason': 'x'}]))

    def test_cc_disqualified_all_false(self):
        self.assertTrue(_check_disqualified([dq('a', 'x')]))

    def test_cc_tie_index_zero(self):
        self.assertEqual(ok(rec([row('a', 1, 1)]))[0]['rank'], 1)

    def test_cc_tie_index_positive_solved_differs(self):
        self.assertEqual(ok(rec([row('a', 3, 1), row('b', 2, 1)]))[1]['rank'], 2)

    def test_cc_tie_index_positive_solved_same_penalty_differs(self):
        self.assertEqual(ok(rec([row('a', 2, 1), row('b', 2, 2)]))[1]['rank'], 2)

    def test_cc_tie_all_true(self):
        self.assertEqual(ok(rec([row('a', 2, 1), row('b', 2, 1)]))[1]['rank'], 1)

    def test_cc_already_disqualified_true(self):
        self.assertEqual(dis(disqualified=[dq('red')], team='red')[1], 'Already disqualified')

    def test_cc_already_disqualified_false_other_team(self):
        self.assertTrue(dis(disqualified=[dq('green')], team='red')[0])

    def test_cc_already_disqualified_false_empty_list(self):
        self.assertTrue(dis(disqualified=[], team='red')[0])

    def test_cc_team_match_case_insensitive(self):
        self.assertTrue(dis(team='RED')[0])

    def test_cc_team_match_none(self):
        self.assertEqual(dis(team='cyan')[1], 'Team not found')

    def test_cc_check_standings_not_list_branch(self):
        self.assertEqual(_check_standings(()), 'Invalid standings')

    def test_cc_check_standings_row_not_dict_branch(self):
        self.assertEqual(_check_standings([None]), 'Invalid standings')

    def test_cc_check_standings_team_branch(self):
        self.assertEqual(_check_standings([row(team=' ')]), 'Invalid standings')

    def test_cc_check_standings_penalty_branch(self):
        self.assertEqual(_check_standings([row(penalty=None)]), 'Invalid standings')

    def test_cc_check_disqualified_not_list_branch(self):
        self.assertFalse(_check_disqualified(()))

    def test_cc_disqualify_invalid_team_branch(self):
        self.assertEqual(dis(team=''), (False, 'Invalid team'))

    def test_cc_disqualify_invalid_reason_branch(self):
        self.assertEqual(dis(reason=''), (False, 'Invalid reason'))

    def test_cc_disqualify_reason_too_long_branch(self):
        self.assertEqual(dis(reason='r' * 250), (False, 'Reason too long'))

    def test_cc_standings_error_branch(self):
        self.assertEqual(dis(standings=[row('a'), row('a')])[1], 'Duplicate team')

    def test_cc_recompute_standings_error_branch(self):
        self.assertEqual(rec([row('a'), row('a')])[1], 'Duplicate team')

    def test_cc_disqualified_error_branch_dis(self):
        self.assertEqual(dis(disqualified=[5])[1], 'Invalid disqualified list')

    def test_cc_disqualified_error_branch_rec(self):
        self.assertEqual(rec(disqualified=[5])[1], 'Invalid disqualified list')

