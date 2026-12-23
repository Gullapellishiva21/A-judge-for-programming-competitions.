# White-box testing, technique: branch coverage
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


class TestBranchCoverage(unittest.TestCase):
    def test_bc_standings_list_false(self):
        self.assertEqual(_check_standings({}), 'Invalid standings')

    def test_bc_standings_list_true_empty(self):
        self.assertIsNone(_check_standings([]))

    def test_bc_row_not_dict(self):
        self.assertEqual(_check_standings(['x']), 'Invalid standings')

    def test_bc_row_missing_key(self):
        self.assertEqual(_check_standings([{'team': 'a'}]), 'Invalid standings')

    def test_bc_row_complete(self):
        self.assertIsNone(_check_standings([row()]))

    def test_bc_team_not_text(self):
        self.assertEqual(_check_standings([row(team=1)]), 'Invalid standings')

    def test_bc_team_text(self):
        self.assertIsNone(_check_standings([row(team='a')]))

    def test_bc_solved_bad(self):
        self.assertEqual(_check_standings([row(solved='1')]), 'Invalid standings')

    def test_bc_solved_good(self):
        self.assertIsNone(_check_standings([row(solved=0)]))

    def test_bc_penalty_bad(self):
        self.assertEqual(_check_standings([row(penalty='1')]), 'Invalid standings')

    def test_bc_penalty_good(self):
        self.assertIsNone(_check_standings([row(penalty=0)]))

    def test_bc_duplicate_found(self):
        self.assertEqual(_check_standings([row('a'), row('A')]), 'Duplicate team')

    def test_bc_duplicate_not_found(self):
        self.assertIsNone(_check_standings([row('a'), row('b')]))

    def test_bc_disqualified_not_list(self):
        self.assertFalse(_check_disqualified({}))

    def test_bc_disqualified_empty_list(self):
        self.assertTrue(_check_disqualified([]))

    def test_bc_disqualified_item_not_dict(self):
        self.assertFalse(_check_disqualified(['a']))

    def test_bc_disqualified_item_team_bad(self):
        self.assertFalse(_check_disqualified([dq(team='')]))

    def test_bc_disqualified_item_reason_bad(self):
        self.assertFalse(_check_disqualified([dq(reason='')]))

    def test_bc_disqualified_item_good(self):
        self.assertTrue(_check_disqualified([dq()]))

    def test_bc_recompute_standings_error(self):
        self.assertEqual(rec('x')[1], 'Invalid standings')

    def test_bc_recompute_standings_ok(self):
        self.assertTrue(rec()[0])

    def test_bc_recompute_disqualified_error(self):
        self.assertEqual(rec(disqualified='x')[1], 'Invalid disqualified list')

    def test_bc_recompute_disqualified_ok(self):
        self.assertTrue(rec(disqualified=[])[0])

    def test_bc_recompute_first_row_rank_one(self):
        self.assertEqual(ok(rec([row('a', 1, 1)]))[0]['rank'], 1)

    def test_bc_recompute_tie_true(self):
        self.assertEqual([r['rank'] for r in ok(rec([row('a', 1, 1), row('b', 1, 1)]))], [1, 1])

    def test_bc_recompute_tie_false_penalty(self):
        self.assertEqual([r['rank'] for r in ok(rec([row('a', 1, 1), row('b', 1, 2)]))], [1, 2])

    def test_bc_recompute_tie_false_solved(self):
        self.assertEqual([r['rank'] for r in ok(rec([row('a', 2, 1), row('b', 1, 1)]))], [1, 2])

    def test_bc_recompute_loop_empty(self):
        self.assertEqual(rec([]), (True, []))

    def test_bc_disqualify_standings_error(self):
        self.assertEqual(dis('x')[1], 'Invalid standings')

    def test_bc_disqualify_standings_ok(self):
        self.assertTrue(dis()[0])

    def test_bc_disqualify_list_error(self):
        self.assertEqual(dis(disqualified='x')[1], 'Invalid disqualified list')

    def test_bc_disqualify_team_error(self):
        self.assertEqual(dis(team=1)[1], 'Invalid team')

    def test_bc_disqualify_team_ok(self):
        self.assertTrue(dis(team='red')[0])

    def test_bc_disqualify_reason_error(self):
        self.assertEqual(dis(reason=1)[1], 'Invalid reason')

    def test_bc_disqualify_reason_ok(self):
        self.assertTrue(dis(reason='r')[0])

    def test_bc_disqualify_reason_long(self):
        self.assertEqual(dis(reason='r' * 201)[1], 'Reason too long')

    def test_bc_disqualify_reason_short(self):
        self.assertTrue(dis(reason='r' * 200)[0])

    def test_bc_disqualify_team_missing(self):
        self.assertEqual(dis(team='nobody')[1], 'Team not found')

    def test_bc_disqualify_team_found(self):
        self.assertTrue(dis(team='blue')[0])

    def test_bc_disqualify_already(self):
        self.assertEqual(dis(disqualified=[dq('blue')], team='blue')[1], 'Already disqualified')

    def test_bc_disqualify_not_yet(self):
        self.assertTrue(dis(disqualified=[dq('green')], team='blue')[0])

