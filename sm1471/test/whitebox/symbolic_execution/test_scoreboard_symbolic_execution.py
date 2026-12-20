# White-box testing, technique: symbolic execution and concolic testing
# Tool: unittest (coverage.py for coverage). Function under test: is_frozen and build_scoreboard in scoreboard.py
# Each test states its input and expected result; run to see the actual result.

import unittest
from sm1471.scoreboard import is_frozen, build_scoreboard


def sub(team="red", problem="A", minute=10, verdict="AC"):
    return {"team": team, "problem": problem, "minute": minute, "verdict": verdict}


def row(team, solved, penalty):
    return {"team": team, "solved": solved, "penalty": penalty}


class TestIsFrozenPaths(unittest.TestCase):
    def test_F1_current_minute_invalid(self):
        self.assertEqual(is_frozen(-3, 10), (False, "Invalid current minute"))

    def test_F2_no_freeze_minute(self):
        self.assertEqual(is_frozen(4, None), (True, False))

    def test_F3_freeze_minute_invalid(self):
        self.assertEqual(is_frozen(4, "9"), (False, "Invalid freeze minute"))

    def test_F4_current_at_or_after_freeze(self):
        self.assertEqual(is_frozen(9, 9), (True, True))

    def test_F5_current_before_freeze(self):
        self.assertEqual(is_frozen(8, 9), (True, False))


class TestBuildValidationPaths(unittest.TestCase):
    def test_S1_submissions_not_a_list(self):
        self.assertEqual(build_scoreboard((), 5), (False, "Invalid submissions"))

    def test_S2_role_invalid(self):
        self.assertEqual(build_scoreboard([], 5, None, "guest"), (False, "Invalid role"))

    def test_S3a_current_minute_invalid(self):
        self.assertEqual(build_scoreboard([], -1), (False, "Invalid current minute"))

    def test_S3b_freeze_minute_invalid(self):
        self.assertEqual(build_scoreboard([], 5, 2.5), (False, "Invalid freeze minute"))

    def test_S4a_submission_not_a_dict(self):
        self.assertEqual(build_scoreboard(["x"], 5), (False, "Invalid submission"))

    def test_S4b_submission_missing_a_key(self):
        self.assertEqual(build_scoreboard([{"team": "a", "problem": "A", "minute": 1}], 5), (False, "Invalid submission"))

    def test_S5_team_invalid(self):
        self.assertEqual(build_scoreboard([sub(team=" ")], 5), (False, "Invalid submission"))

    def test_S6_problem_invalid(self):
        self.assertEqual(build_scoreboard([sub(problem=3)], 5), (False, "Invalid submission"))

    def test_S7_minute_invalid(self):
        self.assertEqual(build_scoreboard([sub(minute=True)], 5), (False, "Invalid submission"))

    def test_S8_verdict_invalid(self):
        self.assertEqual(build_scoreboard([sub(verdict="PASS")], 5), (False, "Invalid verdict"))

    def test_S9_no_submissions(self):
        self.assertEqual(build_scoreboard([], 5), (True, []))


class TestBuildProcessingPaths(unittest.TestCase):
    def test_P1_participant_frozen_hides_late_submission(self):
        self.assertEqual(build_scoreboard([sub(minute=80)], 90, 60), (True, [row("red", 0, 0)]))

    def test_P2_submission_after_solve_ignored(self):
        self.assertEqual(build_scoreboard([sub(minute=5), sub(minute=6, verdict="RE")], 90), (True, [row("red", 1, 5)]))

    def test_P3_accepted_solves_problem(self):
        self.assertEqual(build_scoreboard([sub(minute=15)], 90), (True, [row("red", 1, 15)]))

    def test_P4_wrong_adds_20_penalty_once_solved(self):
        self.assertEqual(build_scoreboard([sub(minute=5, verdict="TLE"), sub(minute=15)], 90), (True, [row("red", 1, 35)]))

    def test_P5_compile_error_ignored(self):
        self.assertEqual(build_scoreboard([sub(minute=5, verdict="CE"), sub(minute=15)], 90), (True, [row("red", 1, 15)]))

    def test_P6_ranking_by_solved_then_penalty_then_name(self):
        subs = [sub("c", "A", 9), sub("b", "A", 9), sub("a", "A", 20), sub("d", "A", 1), sub("d", "B", 1)]
        self.assertEqual([r["team"] for r in build_scoreboard(subs, 90)[1]], ["d", "b", "c", "a"])

    def test_P7_admin_not_frozen(self):
        self.assertEqual(build_scoreboard([sub(minute=80)], 90, 60, "admin"), (True, [row("red", 1, 80)]))

    def test_P8_current_before_freeze_not_frozen(self):
        self.assertEqual(build_scoreboard([sub(minute=80)], 50, 60), (True, [row("red", 1, 80)]))

    def test_P9_same_minute_accepted_sorted_first(self):
        self.assertEqual(build_scoreboard([sub(minute=7, verdict="WA"), sub(minute=7)], 90), (True, [row("red", 1, 7)]))


class TestConcolicRuns(unittest.TestCase):
    def test_run_1_start(self):
        subs = [sub("red", "A", 30, "WA"), sub("red", "A", 40)]
        self.assertEqual(build_scoreboard(subs, 100, 50), (True, [row("red", 1, 60)]))

    def test_run_2_negate_minute_before_freeze(self):
        subs = [sub("red", "A", 30, "WA"), sub("red", "A", 50)]
        self.assertEqual(build_scoreboard(subs, 100, 50), (True, [row("red", 0, 0)]))

    def test_run_3_negate_participant_role(self):
        subs = [sub("red", "A", 30, "WA"), sub("red", "A", 50)]
        self.assertEqual(build_scoreboard(subs, 100, 50, "admin"), (True, [row("red", 1, 70)]))

    def test_run_4_negate_frozen(self):
        subs = [sub("red", "A", 30, "WA"), sub("red", "A", 50)]
        self.assertEqual(build_scoreboard(subs, 49, 50), (True, [row("red", 1, 70)]))

    def test_run_5_negate_verdict_is_ac(self):
        subs = [sub("red", "A", 30, "CE"), sub("red", "A", 40)]
        self.assertEqual(build_scoreboard(subs, 100, 50), (True, [row("red", 1, 40)]))

    def test_run_6_negate_not_solved_yet(self):
        subs = [sub("red", "A", 30), sub("red", "A", 40, "WA")]
        self.assertEqual(build_scoreboard(subs, 100, 50), (True, [row("red", 1, 30)]))


if __name__ == "__main__":
    unittest.main()
