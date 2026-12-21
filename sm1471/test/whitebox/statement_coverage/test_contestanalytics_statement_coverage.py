# White-box testing, technique: statement coverage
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


class TestStatementCoverage(unittest.TestCase):
    def test_is_number_int(self):
        self.assertTrue(_is_number(3))

    def test_is_number_float(self):
        self.assertTrue(_is_number(2.5))

    def test_is_number_bool_rejected(self):
        self.assertFalse(_is_number(True))

    def test_is_number_string_rejected(self):
        self.assertFalse(_is_number("3"))

    def test_rate_zero_total(self):
        self.assertEqual(_rate(0, 0), 0.0)

    def test_rate_normal(self):
        self.assertEqual(_rate(1, 3), 33.33)

    def test_not_list_statement(self):
        self.assertEqual(get_contest_analytics(5), (False, "Invalid submissions"))

    def test_not_dict_statement(self):
        self.assertEqual(get_contest_analytics([1]), (False, "Invalid submission"))

    def test_missing_key_statement(self):
        self.assertEqual(get_contest_analytics([{"id": 1}]), (False, "Invalid submission"))

    def test_bad_team_statement(self):
        self.assertEqual(get_contest_analytics([sub(team=1)]), (False, "Invalid submission"))

    def test_bad_problem_statement(self):
        self.assertEqual(get_contest_analytics([sub(problem=" ")]), (False, "Invalid submission"))

    def test_bad_minute_statement(self):
        self.assertEqual(get_contest_analytics([sub(minute=-1)]), (False, "Invalid submission"))

    def test_bad_verdict_statement(self):
        self.assertEqual(get_contest_analytics([sub(verdict="")]), (False, "Invalid submission"))

    def test_empty_statement(self):
        data = ok([])
        self.assertIsNone(data["easiest_problem"])

    def test_full_run_statement(self):
        data = ok([sub(1, "red", "A", 9, "WA"), sub(2, "red", "A", 4, "AC"),
                   sub(3, "blue", "A", 2, "AC"), sub(4, "blue", "B", 6, "AC"),
                   sub(5, "blue", "B", 8, "WA")])
        self.assertEqual(data["total_submissions"], 5)
        self.assertEqual(data["accepted_submissions"], 3)
        self.assertEqual(data["acceptance_rate"], 60.0)
        self.assertEqual(data["teams"], 2)
        self.assertEqual(data["verdicts"], {"AC": 3, "WA": 2})
        self.assertEqual(data["problems"]["A"]["first_solve_minute"], 2)
        self.assertEqual(data["problems"]["A"]["teams_solved"], 2)
        self.assertEqual(data["problems"]["B"]["acceptance_rate"], 50.0)
        self.assertEqual(data["easiest_problem"], "A")
        self.assertEqual(data["hardest_problem"], "B")


if __name__ == "__main__":
    unittest.main()
