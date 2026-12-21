# White-box testing, technique: symbolic execution and concolic testing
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


class TestSymbolicExecution(unittest.TestCase):
    def test_path_not_list(self):
        self.assertEqual(get_contest_analytics(0), (False, "Invalid submissions"))

    def test_path_element_not_dict(self):
        self.assertEqual(get_contest_analytics(["s"]), (False, "Invalid submission"))

    def test_path_missing_key(self):
        self.assertEqual(get_contest_analytics([{"id": 1, "team": "a", "problem": "A", "minute": 1}]), (False, "Invalid submission"))

    def test_path_team_not_str(self):
        self.assertEqual(get_contest_analytics([sub(team=0)]), (False, "Invalid submission"))

    def test_path_team_blank(self):
        self.assertEqual(get_contest_analytics([sub(team="\t")]), (False, "Invalid submission"))

    def test_path_problem_not_str(self):
        self.assertEqual(get_contest_analytics([sub(problem=[])]), (False, "Invalid submission"))

    def test_path_problem_blank(self):
        self.assertEqual(get_contest_analytics([sub(problem=" ")]), (False, "Invalid submission"))

    def test_path_minute_not_number(self):
        self.assertEqual(get_contest_analytics([sub(minute="0")]), (False, "Invalid submission"))

    def test_path_minute_negative(self):
        self.assertEqual(get_contest_analytics([sub(minute=-0.5)]), (False, "Invalid submission"))

    def test_path_verdict_not_str(self):
        self.assertEqual(get_contest_analytics([sub(verdict=0)]), (False, "Invalid submission"))

    def test_path_verdict_blank(self):
        self.assertEqual(get_contest_analytics([sub(verdict="")]), (False, "Invalid submission"))

    def test_path_empty_list(self):
        data = ok([])
        self.assertEqual((data["total_submissions"], data["easiest_problem"]), (0, None))

    def test_path_one_rejected_submission(self):
        data = ok([sub(verdict="WA")])
        self.assertEqual((data["accepted_submissions"], data["problems"]["A"]["first_solve_minute"]), (0, None))

    def test_path_one_accepted_submission(self):
        data = ok([sub(minute=6)])
        self.assertEqual((data["accepted_submissions"], data["problems"]["A"]["first_solve_minute"]), (1, 6))

    def test_path_second_accept_earlier(self):
        data = ok([sub(1, minute=8), sub(2, "b", minute=5)])
        self.assertEqual(data["problems"]["A"]["first_solve_minute"], 5)

    def test_path_second_accept_later(self):
        data = ok([sub(1, minute=5), sub(2, "b", minute=8)])
        self.assertEqual(data["problems"]["A"]["first_solve_minute"], 5)

    def test_path_new_problem_each_iteration(self):
        data = ok([sub(1, problem="A"), sub(2, problem="B"), sub(3, problem="C")])
        self.assertEqual(sorted(data["problems"]), ["A", "B", "C"])

    def test_concolic_run_1(self):
        data = ok([sub(1, "x", "P", 3, "AC")])
        self.assertEqual(data["acceptance_rate"], 100.0)

    def test_concolic_run_2(self):
        data = ok([sub(1, "x", "P", 3, "WA"), sub(2, "x", "P", 4, "AC")])
        self.assertEqual(data["acceptance_rate"], 50.0)

    def test_concolic_run_3_flip_minute_comparison(self):
        data = ok([sub(1, "x", "P", 4, "AC"), sub(2, "y", "P", 3, "AC")])
        self.assertEqual(data["problems"]["P"]["first_solve_minute"], 3)

    def test_concolic_run_4_flip_verdict(self):
        data = ok([sub(1, "x", "P", 4, "AC"), sub(2, "y", "P", 3, "WA")])
        self.assertEqual(data["problems"]["P"]["first_solve_minute"], 4)


if __name__ == "__main__":
    unittest.main()
