# Black-box testing, technique: category partition
# Tool: unittest (coverage.py for coverage). Function under test: is_frozen and build_scoreboard in scoreboard.py
# Each test states its input and expected result; run to see the actual result.

import unittest
from sm1471.scoreboard import is_frozen, build_scoreboard


def sub(team="red", problem="A", minute=10, verdict="AC"):
    return {"team": team, "problem": problem, "minute": minute, "verdict": verdict}


def row(team, solved, penalty):
    return {"team": team, "solved": solved, "penalty": penalty}


class TestIsFrozen(unittest.TestCase):
    def test_no_freeze_set(self):
        self.assertEqual(is_frozen(50, None), (True, False))

    def test_before_freeze(self):
        self.assertEqual(is_frozen(30, 60), (True, False))

    def test_after_freeze(self):
        self.assertEqual(is_frozen(90, 60), (True, True))

    def test_current_minute_invalid(self):
        for value in (None, "5", 1.5, -1, True, []):
            with self.subTest(value=value):
                self.assertEqual(is_frozen(value, 60), (False, "Invalid current minute"))

    def test_freeze_minute_invalid(self):
        for value in ("5", 1.5, -1, True, []):
            with self.subTest(value=value):
                self.assertEqual(is_frozen(10, value), (False, "Invalid freeze minute"))


class TestScoreboardNoFreeze(unittest.TestCase):
    def test_empty_submissions(self):
        self.assertEqual(build_scoreboard([], 10), (True, []))

    def test_one_correct_submission(self):
        self.assertEqual(build_scoreboard([sub(minute=15)], 100), (True, [row("red", 1, 15)]))

    def test_one_wrong_submission(self):
        self.assertEqual(build_scoreboard([sub(verdict="WA")], 100), (True, [row("red", 0, 0)]))

    def test_wrong_then_correct_adds_penalty(self):
        subs = [sub(minute=5, verdict="WA"), sub(minute=30)]
        self.assertEqual(build_scoreboard(subs, 100), (True, [row("red", 1, 50)]))

    def test_two_wrong_then_correct(self):
        subs = [sub(minute=5, verdict="WA"), sub(minute=6, verdict="TLE"), sub(minute=30)]
        self.assertEqual(build_scoreboard(subs, 100), (True, [row("red", 1, 70)]))

    def test_runtime_error_counts_as_wrong(self):
        subs = [sub(minute=5, verdict="RE"), sub(minute=30)]
        self.assertEqual(build_scoreboard(subs, 100)[1][0]["penalty"], 50)

    def test_compile_error_does_not_count(self):
        subs = [sub(minute=5, verdict="CE"), sub(minute=30)]
        self.assertEqual(build_scoreboard(subs, 100)[1][0]["penalty"], 30)

    def test_submissions_after_solving_are_ignored(self):
        subs = [sub(minute=30), sub(minute=40, verdict="WA"), sub(minute=50)]
        self.assertEqual(build_scoreboard(subs, 100), (True, [row("red", 1, 30)]))

    def test_two_problems_for_one_team(self):
        subs = [sub(problem="A", minute=10), sub(problem="B", minute=20)]
        self.assertEqual(build_scoreboard(subs, 100), (True, [row("red", 2, 30)]))

    def test_wrong_on_unsolved_problem_gives_no_penalty(self):
        subs = [sub(problem="A", minute=10), sub(problem="B", minute=20, verdict="WA")]
        self.assertEqual(build_scoreboard(subs, 100), (True, [row("red", 1, 10)]))

    def test_ranking_by_solved_count(self):
        subs = [sub("red", "A", 10), sub("blue", "A", 10), sub("blue", "B", 20)]
        self.assertEqual([r["team"] for r in build_scoreboard(subs, 100)[1]], ["blue", "red"])

    def test_ranking_tie_broken_by_penalty(self):
        subs = [sub("red", "A", 50), sub("blue", "A", 10)]
        self.assertEqual([r["team"] for r in build_scoreboard(subs, 100)[1]], ["blue", "red"])

    def test_ranking_tie_broken_by_name(self):
        subs = [sub("zed", "A", 10), sub("amy", "A", 10)]
        self.assertEqual([r["team"] for r in build_scoreboard(subs, 100)[1]], ["amy", "zed"])

    def test_unsorted_submissions_are_handled(self):
        subs = [sub(minute=30), sub(minute=5, verdict="WA")]
        self.assertEqual(build_scoreboard(subs, 100), (True, [row("red", 1, 50)]))

    def test_team_with_no_solved_problems_is_listed(self):
        subs = [sub("red", "A", 10), sub("blue", "A", 10, "WA")]
        self.assertEqual(build_scoreboard(subs, 100)[1][1], row("blue", 0, 0))


class TestScoreboardFrozen(unittest.TestCase):
    def setUp(self):
        self.subs = [sub("red", "A", 20), sub("blue", "A", 70), sub("red", "B", 80)]

    def test_participant_does_not_see_submissions_after_freeze(self):
        self.assertEqual(build_scoreboard(self.subs, 100, 60), (True, [row("red", 1, 20), row("blue", 0, 0)]))

    def test_admin_sees_everything(self):
        self.assertEqual(build_scoreboard(self.subs, 100, 60, "admin"), (True, [row("red", 2, 100), row("blue", 1, 70)]))

    def test_unfrozen_when_time_is_before_freeze(self):
        self.assertEqual(build_scoreboard(self.subs, 50, 60), (True, [row("red", 2, 100), row("blue", 1, 70)]))

    def test_no_freeze_minute_shows_everything(self):
        self.assertEqual(build_scoreboard(self.subs, 100), (True, [row("red", 2, 100), row("blue", 1, 70)]))

    def test_team_with_only_hidden_submissions_still_listed(self):
        self.assertEqual(build_scoreboard([sub("red", "A", 70)], 100, 60), (True, [row("red", 0, 0)]))

    def test_hidden_wrong_submission_gives_no_penalty(self):
        subs = [sub("red", "A", 70, "WA"), sub("red", "A", 20)]
        self.assertEqual(build_scoreboard(subs, 100, 60), (True, [row("red", 1, 20)]))


class TestScoreboardInvalid(unittest.TestCase):
    def test_submissions_not_a_list(self):
        for value in (None, "x", {}, 5, ()):
            with self.subTest(value=value):
                self.assertEqual(build_scoreboard(value, 10), (False, "Invalid submissions"))

    def test_role_invalid(self):
        for value in ("Admin", "", None, 5, "judge"):
            with self.subTest(value=value):
                self.assertEqual(build_scoreboard([], 10, None, value), (False, "Invalid role"))

    def test_current_minute_invalid(self):
        self.assertEqual(build_scoreboard([], "10"), (False, "Invalid current minute"))

    def test_freeze_minute_invalid(self):
        self.assertEqual(build_scoreboard([], 10, -5), (False, "Invalid freeze minute"))

    def test_submission_not_a_dict(self):
        self.assertEqual(build_scoreboard([5], 10), (False, "Invalid submission"))

    def test_submission_missing_key(self):
        for key in ("team", "problem", "minute", "verdict"):
            with self.subTest(key=key):
                s = sub()
                del s[key]
                self.assertEqual(build_scoreboard([s], 10), (False, "Invalid submission"))

    def test_team_invalid(self):
        for value in ("", " ", None, 5):
            with self.subTest(value=value):
                self.assertEqual(build_scoreboard([sub(team=value)], 10), (False, "Invalid submission"))

    def test_problem_invalid(self):
        for value in ("", " ", None, 5):
            with self.subTest(value=value):
                self.assertEqual(build_scoreboard([sub(problem=value)], 10), (False, "Invalid submission"))

    def test_minute_invalid(self):
        for value in (-1, 1.5, "5", None, True):
            with self.subTest(value=value):
                self.assertEqual(build_scoreboard([sub(minute=value)], 10), (False, "Invalid submission"))

    def test_verdict_invalid(self):
        for value in ("ac", "OK", "", None, 5):
            with self.subTest(value=value):
                self.assertEqual(build_scoreboard([sub(verdict=value)], 10), (False, "Invalid verdict"))

    def test_input_list_is_not_modified(self):
        subs = [sub(minute=30), sub(minute=5, verdict="WA")]
        build_scoreboard(subs, 100)
        self.assertEqual([s["minute"] for s in subs], [30, 5])


if __name__ == "__main__":
    unittest.main()
