# White-box testing, technique: statement coverage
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


class TestStatementCoverage(unittest.TestCase):
    def test_sc_check_standings_not_list(self):
        self.assertEqual(_check_standings(None), 'Invalid standings')

    def test_sc_check_standings_bad_row(self):
        self.assertEqual(_check_standings([5]), 'Invalid standings')

    def test_sc_check_standings_bad_team(self):
        self.assertEqual(_check_standings([row(team='')]), 'Invalid standings')

    def test_sc_check_standings_bad_solved(self):
        self.assertEqual(_check_standings([row(solved=-1)]), 'Invalid standings')

    def test_sc_check_standings_bad_penalty(self):
        self.assertEqual(_check_standings([row(penalty=-1)]), 'Invalid standings')

    def test_sc_check_standings_duplicate(self):
        self.assertEqual(_check_standings([row('a'), row('a')]), 'Duplicate team')

    def test_sc_check_standings_ok(self):
        self.assertIsNone(_check_standings(table()))

    def test_sc_check_disqualified_not_list(self):
        self.assertFalse(_check_disqualified(None))

    def test_sc_check_disqualified_bad_item(self):
        self.assertFalse(_check_disqualified([5]))

    def test_sc_check_disqualified_ok(self):
        self.assertTrue(_check_disqualified([dq()]))

    def test_sc_is_text_true(self):
        self.assertTrue(_is_text('a'))

    def test_sc_is_text_false(self):
        self.assertFalse(_is_text(''))

    def test_sc_is_number_true(self):
        self.assertTrue(_is_number(1))

    def test_sc_is_number_false(self):
        self.assertFalse(_is_number(-1))

    def test_sc_recompute_invalid_standings(self):
        self.assertEqual(rec(None), (False, 'Invalid standings'))

    def test_sc_recompute_invalid_disqualified(self):
        self.assertEqual(rec(disqualified=None), (False, 'Invalid disqualified list'))

    def test_sc_recompute_ranks(self):
        self.assertEqual(rec(), (True, [rk(1, 'blue', 3, 100), rk(1, 'red', 3, 100), rk(3, 'green', 2, 50)]))

    def test_sc_disqualify_invalid_standings(self):
        self.assertEqual(dis(None), (False, 'Invalid standings'))

    def test_sc_disqualify_invalid_disqualified(self):
        self.assertEqual(dis(disqualified=None), (False, 'Invalid disqualified list'))

    def test_sc_disqualify_invalid_team(self):
        self.assertEqual(dis(team=None), (False, 'Invalid team'))

    def test_sc_disqualify_invalid_reason(self):
        self.assertEqual(dis(reason=None), (False, 'Invalid reason'))

    def test_sc_disqualify_reason_too_long(self):
        self.assertEqual(dis(reason='x' * 201), (False, 'Reason too long'))

    def test_sc_disqualify_team_not_found(self):
        self.assertEqual(dis(team='zzz'), (False, 'Team not found'))

    def test_sc_disqualify_already(self):
        self.assertEqual(dis(disqualified=[dq('red')]), (False, 'Already disqualified'))

    def test_sc_disqualify_success(self):
        self.assertEqual(ok(dis())['disqualified'], [dq('red')])

