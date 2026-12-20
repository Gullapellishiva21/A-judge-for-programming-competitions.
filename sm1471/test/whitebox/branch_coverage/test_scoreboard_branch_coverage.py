# White-box testing, technique: branch coverage
# Tool: unittest (coverage.py for coverage). Function under test: is_frozen and build_scoreboard in scoreboard.py
# Each test states its input and expected result; run to see the actual result.

import unittest
from sm1471.scoreboard import is_frozen, build_scoreboard


def sub(team="red", problem="A", minute=10, verdict="AC"):
    return {"team": team, "problem": problem, "minute": minute, "verdict": verdict}


def row(team, solved, penalty):
    return {"team": team, "solved": solved, "penalty": penalty}


class TestIsFrozenBranches(unittest.TestCase):
    def test_current_invalid_true(self):
        self.assertEqual(is_frozen(-1, 5), (False, "Invalid current minute"))

    def test_current_invalid_false(self):
        self.assertTrue(is_frozen(0, 5)[0])

    def test_freeze_none_true(self):
        self.assertEqual(is_frozen(5, None), (True, False))

    def test_freeze_none_false(self):
        self.assertEqual(is_frozen(5, 6), (True, False))

    def test_freeze_invalid_true(self):
        self.assertEqual(is_frozen(5, 1.5), (False, "Invalid freeze minute"))

    def test_freeze_invalid_false(self):
        self.assertEqual(is_frozen(5, 5), (True, True))

    def test_comparison_false(self):
        self.assertEqual(is_frozen(4, 5), (True, False))


class TestBuildBranches(unittest.TestCase):
    def test_list_check_true(self):
        self.assertEqual(build_scoreboard(None, 5), (False, "Invalid submissions"))

    def test_list_check_false(self):
        self.assertTrue(build_scoreboard([], 5)[0])

    def test_role_check_true(self):
        self.assertEqual(build_scoreboard([], 5, None, "x"), (False, "Invalid role"))

    def test_role_check_false(self):
        self.assertTrue(build_scoreboard([], 5, None, "admin")[0])

    def test_time_check_true(self):
        self.assertEqual(build_scoreboard([], None), (False, "Invalid current minute"))

    def test_time_check_false(self):
        self.assertTrue(build_scoreboard([], 5, 3)[0])

    def test_loop_not_entered(self):
        self.assertEqual(build_scoreboard([], 5), (True, []))

    def test_loop_entered_once(self):
        self.assertEqual(len(build_scoreboard([sub()], 50)[1]), 1)

    def test_loop_entered_many_times(self):
        self.assertEqual(len(build_scoreboard([sub("a"), sub("b"), sub("c")], 50)[1]), 3)

    def test_dict_check_true(self):
        self.assertEqual(build_scoreboard([None], 5), (False, "Invalid submission"))

    def test_keys_check_true(self):
        self.assertEqual(build_scoreboard([{"team": "a"}], 5), (False, "Invalid submission"))

    def test_dict_and_keys_check_false(self):
        self.assertTrue(build_scoreboard([sub()], 50)[0])

    def test_team_check_true(self):
        self.assertEqual(build_scoreboard([sub(team=5)], 5), (False, "Invalid submission"))

    def test_problem_check_true(self):
        self.assertEqual(build_scoreboard([sub(problem=5)], 5), (False, "Invalid submission"))

    def test_minute_check_true(self):
        self.assertEqual(build_scoreboard([sub(minute="1")], 5), (False, "Invalid submission"))

    def test_verdict_check_true(self):
        self.assertEqual(build_scoreboard([sub(verdict="ok")], 5), (False, "Invalid verdict"))

    def test_hide_from_set_for_frozen_participant(self):
        self.assertEqual(build_scoreboard([sub(minute=70)], 100, 60), (True, [row("red", 0, 0)]))

    def test_hide_from_not_set_for_admin(self):
        self.assertEqual(build_scoreboard([sub(minute=70)], 100, 60, "admin"), (True, [row("red", 1, 70)]))

    def test_hide_from_not_set_when_not_frozen(self):
        self.assertEqual(build_scoreboard([sub(minute=70)], 50, 60), (True, [row("red", 1, 70)]))

    def test_hide_check_true(self):
        self.assertEqual(build_scoreboard([sub(minute=61)], 100, 60), (True, [row("red", 0, 0)]))

    def test_hide_check_false_visible_submission(self):
        self.assertEqual(build_scoreboard([sub(minute=59)], 100, 60), (True, [row("red", 1, 59)]))

    def test_solved_check_true(self):
        self.assertEqual(build_scoreboard([sub(minute=1), sub(minute=2)], 50), (True, [row("red", 1, 1)]))

    def test_solved_check_false(self):
        self.assertEqual(build_scoreboard([sub(minute=3)], 50), (True, [row("red", 1, 3)]))

    def test_accepted_true(self):
        self.assertEqual(build_scoreboard([sub(minute=3)], 50)[1][0]["solved"], 1)

    def test_accepted_false_wrong_branch(self):
        self.assertEqual(build_scoreboard([sub(verdict="TLE"), sub(minute=20)], 50)[1][0]["penalty"], 40)

    def test_accepted_false_compile_error_branch(self):
        self.assertEqual(build_scoreboard([sub(verdict="CE"), sub(minute=20)], 50)[1][0]["penalty"], 20)

    def test_no_solved_problems_branch(self):
        self.assertEqual(build_scoreboard([sub(verdict="WA")], 50), (True, [row("red", 0, 0)]))

    def test_sorting_by_solved(self):
        subs = [sub("a", "A", 5), sub("b", "A", 5), sub("b", "B", 6)]
        self.assertEqual(build_scoreboard(subs, 50)[1][0]["team"], "b")


if __name__ == "__main__":
    unittest.main()
