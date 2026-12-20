# White-box testing, technique: statement coverage
# Tool: unittest (coverage.py for coverage). Function under test: is_frozen and build_scoreboard in scoreboard.py
# Each test states its input and expected result; run to see the actual result.

import unittest
from sm1471.scoreboard import is_frozen, build_scoreboard


def sub(team="red", problem="A", minute=10, verdict="AC"):
    return {"team": team, "problem": problem, "minute": minute, "verdict": verdict}


def row(team, solved, penalty):
    return {"team": team, "solved": solved, "penalty": penalty}


class TestEveryStatement(unittest.TestCase):
    def test_is_frozen_invalid_current(self):
        self.assertEqual(is_frozen("x", 5), (False, "Invalid current minute"))

    def test_is_frozen_no_freeze(self):
        self.assertEqual(is_frozen(5, None), (True, False))

    def test_is_frozen_invalid_freeze(self):
        self.assertEqual(is_frozen(5, "x"), (False, "Invalid freeze minute"))

    def test_is_frozen_comparison(self):
        self.assertEqual(is_frozen(5, 3), (True, True))

    def test_submissions_not_a_list(self):
        self.assertEqual(build_scoreboard("x", 5), (False, "Invalid submissions"))

    def test_invalid_role(self):
        self.assertEqual(build_scoreboard([], 5, None, "x"), (False, "Invalid role"))

    def test_invalid_time_is_passed_on(self):
        self.assertEqual(build_scoreboard([], "x"), (False, "Invalid current minute"))

    def test_submission_not_a_dict(self):
        self.assertEqual(build_scoreboard([1], 5), (False, "Invalid submission"))

    def test_invalid_team(self):
        self.assertEqual(build_scoreboard([sub(team="")], 5), (False, "Invalid submission"))

    def test_invalid_problem(self):
        self.assertEqual(build_scoreboard([sub(problem="")], 5), (False, "Invalid submission"))

    def test_invalid_minute(self):
        self.assertEqual(build_scoreboard([sub(minute=-1)], 5), (False, "Invalid submission"))

    def test_invalid_verdict(self):
        self.assertEqual(build_scoreboard([sub(verdict="X")], 5), (False, "Invalid verdict"))

    def test_hidden_submission_skipped(self):
        self.assertEqual(build_scoreboard([sub(minute=70)], 100, 60), (True, [row("red", 0, 0)]))

    def test_already_solved_skipped(self):
        self.assertEqual(build_scoreboard([sub(minute=10), sub(minute=20, verdict="WA")], 100), (True, [row("red", 1, 10)]))

    def test_accepted_recorded(self):
        self.assertEqual(build_scoreboard([sub(minute=10)], 100), (True, [row("red", 1, 10)]))

    def test_wrong_recorded(self):
        self.assertEqual(build_scoreboard([sub(minute=10, verdict="WA"), sub(minute=20)], 100), (True, [row("red", 1, 40)]))

    def test_compile_error_ignored(self):
        self.assertEqual(build_scoreboard([sub(minute=10, verdict="CE")], 100), (True, [row("red", 0, 0)]))

    def test_rows_sorted(self):
        self.assertEqual(build_scoreboard([sub("b", minute=5), sub("a", minute=9)], 100)[1][0]["team"], "b")


if __name__ == "__main__":
    unittest.main()
