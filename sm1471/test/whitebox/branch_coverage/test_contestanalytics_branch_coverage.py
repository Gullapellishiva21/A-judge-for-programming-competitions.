# White-box testing, technique: branch coverage
# Tool: unittest (coverage.py for coverage). Function under test: get_contest_analytics in contestanalytics.py
# Each test states its input and expected result; run to see the actual result.

import unittest
from sm1471.contestanalytics import get_contest_analytics, _is_number, _rate


def sub(id=1, team="red", problem="A", minute=10, verdict="AC"):
    return {"id": id, "team": team, "problem": problem, "minute": minute, "verdict": verdict}


def ok(subs):
    result = get_contest_analytics(subs)
    assert result[0] is True, result
    return result[1]


class TestBranchCoverage(unittest.TestCase):
    def test_list_check_true(self):
        self.assertEqual(get_contest_analytics("x"), (False, "Invalid submissions"))

    def test_list_check_false(self):
        self.assertTrue(get_contest_analytics([])[0])

    def test_dict_check_true(self):
        self.assertEqual(get_contest_analytics([3]), (False, "Invalid submission"))

    def test_dict_check_false_keys_check_true(self):
        self.assertEqual(get_contest_analytics([{"id": 1, "team": "a"}]), (False, "Invalid submission"))

    def test_team_check_true(self):
        self.assertEqual(get_contest_analytics([sub(team=None)]), (False, "Invalid submission"))

    def test_problem_check_true(self):
        self.assertEqual(get_contest_analytics([sub(problem=None)]), (False, "Invalid submission"))

    def test_minute_check_true(self):
        self.assertEqual(get_contest_analytics([sub(minute=None)]), (False, "Invalid submission"))

    def test_verdict_check_true(self):
        self.assertEqual(get_contest_analytics([sub(verdict=None)]), (False, "Invalid submission"))

    def test_all_checks_false(self):
        self.assertTrue(get_contest_analytics([sub()])[0])

    def test_loop_zero_iterations(self):
        self.assertEqual(ok([])["total_submissions"], 0)

    def test_loop_many_iterations(self):
        self.assertEqual(ok([sub(1), sub(2), sub(3)])["total_submissions"], 3)

    def test_accepted_branch_true(self):
        self.assertEqual(ok([sub(verdict="AC")])["accepted_submissions"], 1)

    def test_accepted_branch_false(self):
        self.assertEqual(ok([sub(verdict="WA")])["accepted_submissions"], 0)

    def test_first_solve_none_branch(self):
        self.assertEqual(ok([sub(minute=7)])["problems"]["A"]["first_solve_minute"], 7)

    def test_first_solve_smaller_branch(self):
        data = ok([sub(1, minute=7), sub(2, "blue", minute=3)])
        self.assertEqual(data["problems"]["A"]["first_solve_minute"], 3)

    def test_first_solve_not_smaller_branch(self):
        data = ok([sub(1, minute=3), sub(2, "blue", minute=7)])
        self.assertEqual(data["problems"]["A"]["first_solve_minute"], 3)

    def test_rate_total_zero_branch(self):
        self.assertEqual(_rate(0, 0), 0.0)

    def test_rate_total_nonzero_branch(self):
        self.assertEqual(_rate(1, 2), 50.0)

    def test_per_problem_true_branch(self):
        self.assertEqual(ok([sub()])["easiest_problem"], "A")

    def test_per_problem_false_branch(self):
        self.assertIsNone(ok([])["hardest_problem"])


if __name__ == "__main__":
    unittest.main()
