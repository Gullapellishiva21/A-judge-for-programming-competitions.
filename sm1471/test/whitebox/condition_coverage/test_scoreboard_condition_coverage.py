# White-box testing, technique: condition coverage
# Tool: unittest (coverage.py for coverage). Function under test: is_frozen and build_scoreboard in scoreboard.py
# Each test states its input and expected result; run to see the actual result.

import unittest
from sm1471.scoreboard import is_frozen, build_scoreboard


def sub(team="red", problem="A", minute=10, verdict="AC"):
    return {"team": team, "problem": problem, "minute": minute, "verdict": verdict}


def row(team, solved, penalty):
    return {"team": team, "solved": solved, "penalty": penalty}


class TestMinuteConditions(unittest.TestCase):
    def test_is_int_true(self):
        self.assertTrue(is_frozen(1, None)[0])

    def test_is_int_false(self):
        self.assertFalse(is_frozen(1.0, None)[0])

    def test_is_bool_false(self):
        self.assertTrue(is_frozen(2, None)[0])

    def test_is_bool_true(self):
        self.assertFalse(is_frozen(True, None)[0])

    def test_non_negative_true(self):
        self.assertTrue(is_frozen(0, None)[0])

    def test_non_negative_false(self):
        self.assertFalse(is_frozen(-1, None)[0])

    def test_freeze_is_none_true(self):
        self.assertEqual(is_frozen(5, None), (True, False))

    def test_freeze_is_none_false(self):
        self.assertEqual(is_frozen(5, 5), (True, True))

    def test_current_ge_freeze_true(self):
        self.assertEqual(is_frozen(6, 5), (True, True))

    def test_current_ge_freeze_false(self):
        self.assertEqual(is_frozen(4, 5), (True, False))


class TestSubmissionConditions(unittest.TestCase):
    def ok(self, s):
        return build_scoreboard([s], 50)[0]

    def test_is_dict_true(self):
        self.assertTrue(self.ok(sub()))

    def test_is_dict_false(self):
        self.assertFalse(self.ok(5))

    def test_all_keys_present_true(self):
        self.assertTrue(self.ok(sub()))

    def test_all_keys_present_false_team(self):
        self.assertFalse(self.ok({"problem": "A", "minute": 1, "verdict": "AC"}))

    def test_all_keys_present_false_problem(self):
        self.assertFalse(self.ok({"team": "a", "minute": 1, "verdict": "AC"}))

    def test_all_keys_present_false_minute(self):
        self.assertFalse(self.ok({"team": "a", "problem": "A", "verdict": "AC"}))

    def test_all_keys_present_false_verdict(self):
        self.assertFalse(self.ok({"team": "a", "problem": "A", "minute": 1}))

    def test_team_is_str_true(self):
        self.assertTrue(self.ok(sub(team="a")))

    def test_team_is_str_false(self):
        self.assertFalse(self.ok(sub(team=1)))

    def test_team_not_blank_true(self):
        self.assertTrue(self.ok(sub(team=" a ")))

    def test_team_not_blank_false(self):
        self.assertFalse(self.ok(sub(team="  ")))

    def test_problem_is_str_true(self):
        self.assertTrue(self.ok(sub(problem="B")))

    def test_problem_is_str_false(self):
        self.assertFalse(self.ok(sub(problem=None)))

    def test_problem_not_blank_true(self):
        self.assertTrue(self.ok(sub(problem=" B")))

    def test_problem_not_blank_false(self):
        self.assertFalse(self.ok(sub(problem="\t")))

    def test_minute_valid_true(self):
        self.assertTrue(self.ok(sub(minute=0)))

    def test_minute_valid_false(self):
        self.assertFalse(self.ok(sub(minute=-5)))

    def test_verdict_in_list_true(self):
        for v in ("AC", "WA", "TLE", "RE", "CE"):
            with self.subTest(v=v):
                self.assertTrue(self.ok(sub(verdict=v)))

    def test_verdict_in_list_false(self):
        self.assertEqual(build_scoreboard([sub(verdict="ac")], 50), (False, "Invalid verdict"))


class TestOuterConditions(unittest.TestCase):
    def test_freeze_is_valid_false(self):
        self.assertEqual(is_frozen(1, -1), (False, "Invalid freeze minute"))

    def test_submissions_is_list_false(self):
        self.assertEqual(build_scoreboard({}, 5), (False, "Invalid submissions"))

    def test_role_in_roles_false(self):
        self.assertEqual(build_scoreboard([], 5, None, "x"), (False, "Invalid role"))

    def test_time_ok_false(self):
        self.assertEqual(build_scoreboard([], "x"), (False, "Invalid current minute"))


class TestHidingConditions(unittest.TestCase):
    subs = [sub(minute=70)]

    def test_frozen_true_role_participant_true(self):
        self.assertEqual(build_scoreboard(self.subs, 100, 60, "participant")[1][0]["solved"], 0)

    def test_frozen_true_role_participant_false(self):
        self.assertEqual(build_scoreboard(self.subs, 100, 60, "admin")[1][0]["solved"], 1)

    def test_frozen_false_role_participant_true(self):
        self.assertEqual(build_scoreboard(self.subs, 10, 60, "participant")[1][0]["solved"], 1)

    def test_hide_from_is_none_true(self):
        self.assertEqual(build_scoreboard(self.subs, 100)[1][0]["solved"], 1)

    def test_hide_from_is_none_false_minute_at_least_freeze(self):
        self.assertEqual(build_scoreboard(self.subs, 100, 70)[1][0]["solved"], 0)

    def test_hide_from_is_none_false_minute_before_freeze(self):
        self.assertEqual(build_scoreboard(self.subs, 100, 71)[1][0]["solved"], 1)

    def test_verdict_is_ac_true(self):
        self.assertEqual(build_scoreboard([sub()], 50)[1][0]["solved"], 1)

    def test_verdict_is_ac_false_verdict_not_ce_true(self):
        self.assertEqual(build_scoreboard([sub(verdict="WA"), sub(minute=20)], 50)[1][0]["penalty"], 40)

    def test_verdict_is_ac_false_verdict_not_ce_false(self):
        self.assertEqual(build_scoreboard([sub(verdict="CE"), sub(minute=20)], 50)[1][0]["penalty"], 20)

    def test_state_solved_true(self):
        self.assertEqual(build_scoreboard([sub(minute=1), sub(minute=2, verdict="WA")], 50)[1][0]["penalty"], 1)

    def test_state_solved_false(self):
        self.assertEqual(build_scoreboard([sub(minute=2, verdict="WA"), sub(minute=3)], 50)[1][0]["penalty"], 23)


if __name__ == "__main__":
    unittest.main()
