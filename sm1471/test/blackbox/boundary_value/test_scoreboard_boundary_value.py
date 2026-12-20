# Black-box testing, technique: boundary value analysis
# Tool: unittest (coverage.py for coverage). Function under test: is_frozen and build_scoreboard in scoreboard.py
# Each test states its input and expected result; run to see the actual result.

import unittest
from sm1471.scoreboard import is_frozen, build_scoreboard


def sub(team="red", problem="A", minute=10, verdict="AC"):
    return {"team": team, "problem": problem, "minute": minute, "verdict": verdict}


def row(team, solved, penalty):
    return {"team": team, "solved": solved, "penalty": penalty}


class TestMinuteBoundaries(unittest.TestCase):
    def test_current_minute_minus_1(self):
        self.assertEqual(is_frozen(-1, 10), (False, "Invalid current minute"))

    def test_current_minute_0(self):
        self.assertEqual(is_frozen(0, 10), (True, False))

    def test_current_minute_1(self):
        self.assertEqual(is_frozen(1, 10), (True, False))

    def test_freeze_minute_minus_1(self):
        self.assertEqual(is_frozen(5, -1), (False, "Invalid freeze minute"))

    def test_freeze_minute_0_and_current_0(self):
        self.assertEqual(is_frozen(0, 0), (True, True))

    def test_freeze_minute_1(self):
        self.assertEqual(is_frozen(0, 1), (True, False))

    def test_current_just_before_freeze(self):
        self.assertEqual(is_frozen(59, 60), (True, False))

    def test_current_equal_to_freeze(self):
        self.assertEqual(is_frozen(60, 60), (True, True))

    def test_current_just_after_freeze(self):
        self.assertEqual(is_frozen(61, 60), (True, True))

    def test_very_large_minutes(self):
        self.assertEqual(is_frozen(10 ** 9, 10 ** 9), (True, True))


class TestSubmissionMinuteBoundaries(unittest.TestCase):
    def test_submission_minute_minus_1(self):
        self.assertEqual(build_scoreboard([sub(minute=-1)], 10), (False, "Invalid submission"))

    def test_submission_minute_0(self):
        self.assertEqual(build_scoreboard([sub(minute=0)], 10), (True, [row("red", 1, 0)]))

    def test_submission_minute_1(self):
        self.assertEqual(build_scoreboard([sub(minute=1)], 10), (True, [row("red", 1, 1)]))

    def test_submission_just_before_freeze_is_visible(self):
        self.assertEqual(build_scoreboard([sub(minute=59)], 100, 60), (True, [row("red", 1, 59)]))

    def test_submission_at_freeze_is_hidden(self):
        self.assertEqual(build_scoreboard([sub(minute=60)], 100, 60), (True, [row("red", 0, 0)]))

    def test_submission_just_after_freeze_is_hidden(self):
        self.assertEqual(build_scoreboard([sub(minute=61)], 100, 60), (True, [row("red", 0, 0)]))

    def test_submission_at_freeze_visible_to_admin(self):
        self.assertEqual(build_scoreboard([sub(minute=60)], 100, 60, "admin"), (True, [row("red", 1, 60)]))

    def test_current_just_before_freeze_shows_everything(self):
        self.assertEqual(build_scoreboard([sub(minute=60)], 59, 60), (True, [row("red", 1, 60)]))

    def test_current_at_freeze_hides_freeze_minute_submission(self):
        self.assertEqual(build_scoreboard([sub(minute=60)], 60, 60), (True, [row("red", 0, 0)]))

    def test_freeze_at_minute_0_hides_everything_for_participants(self):
        self.assertEqual(build_scoreboard([sub(minute=0)], 0, 0), (True, [row("red", 0, 0)]))

    def test_freeze_none_never_hides(self):
        self.assertEqual(build_scoreboard([sub(minute=10 ** 6)], 10 ** 6), (True, [row("red", 1, 10 ** 6)]))


class TestInvalidInputBoundaries(unittest.TestCase):
    def test_submissions_empty_tuple(self):
        self.assertEqual(build_scoreboard((), 5), (False, "Invalid submissions"))

    def test_role_empty_string(self):
        self.assertEqual(build_scoreboard([], 5, None, ""), (False, "Invalid role"))

    def test_current_minute_minus_1_in_build(self):
        self.assertEqual(build_scoreboard([], -1), (False, "Invalid current minute"))

    def test_freeze_minute_minus_1_in_build(self):
        self.assertEqual(build_scoreboard([], 5, -1), (False, "Invalid freeze minute"))

    def test_submission_with_3_of_4_keys(self):
        self.assertEqual(build_scoreboard([{"team": "a", "problem": "A", "minute": 1}], 5), (False, "Invalid submission"))

    def test_submission_empty_dict(self):
        self.assertEqual(build_scoreboard([{}], 5), (False, "Invalid submission"))

    def test_verdict_empty_string(self):
        self.assertEqual(build_scoreboard([sub(verdict="")], 5), (False, "Invalid verdict"))

    def test_verdict_lowercase(self):
        self.assertEqual(build_scoreboard([sub(verdict="ac")], 5), (False, "Invalid verdict"))


class TestListSizeAndPenaltyBoundaries(unittest.TestCase):
    def test_0_submissions(self):
        self.assertEqual(build_scoreboard([], 5), (True, []))

    def test_1_submission(self):
        self.assertEqual(len(build_scoreboard([sub()], 50)[1]), 1)

    def test_2_submissions_same_team(self):
        self.assertEqual(len(build_scoreboard([sub(), sub(problem="B")], 50)[1]), 1)

    def test_2_submissions_two_teams(self):
        self.assertEqual(len(build_scoreboard([sub("a"), sub("b")], 50)[1]), 2)

    def test_0_wrong_before_solve(self):
        self.assertEqual(build_scoreboard([sub(minute=10)], 50)[1][0]["penalty"], 10)

    def test_1_wrong_before_solve(self):
        subs = [sub(minute=1, verdict="WA"), sub(minute=10)]
        self.assertEqual(build_scoreboard(subs, 50)[1][0]["penalty"], 30)

    def test_2_wrong_before_solve(self):
        subs = [sub(minute=1, verdict="WA"), sub(minute=2, verdict="WA"), sub(minute=10)]
        self.assertEqual(build_scoreboard(subs, 50)[1][0]["penalty"], 50)

    def test_solved_equal_penalty_equal_sorted_by_name(self):
        subs = [sub("b", minute=5), sub("a", minute=5)]
        self.assertEqual([r["team"] for r in build_scoreboard(subs, 50)[1]], ["a", "b"])

    def test_correct_and_wrong_in_same_minute_correct_counts_first(self):
        subs = [sub(minute=10, verdict="WA"), sub(minute=10)]
        self.assertEqual(build_scoreboard(subs, 50), (True, [row("red", 1, 10)]))

    def test_penalty_differs_by_1_minute(self):
        subs = [sub("a", minute=6), sub("b", minute=5)]
        self.assertEqual([r["team"] for r in build_scoreboard(subs, 50)[1]], ["b", "a"])

    def test_team_name_one_character(self):
        self.assertTrue(build_scoreboard([sub(team="a")], 5)[0])

    def test_team_name_only_space(self):
        self.assertEqual(build_scoreboard([sub(team=" ")], 5), (False, "Invalid submission"))

    def test_problem_name_one_character(self):
        self.assertTrue(build_scoreboard([sub(problem="Z")], 5)[0])

    def test_problem_name_empty(self):
        self.assertEqual(build_scoreboard([sub(problem="")], 5), (False, "Invalid submission"))


if __name__ == "__main__":
    unittest.main()
