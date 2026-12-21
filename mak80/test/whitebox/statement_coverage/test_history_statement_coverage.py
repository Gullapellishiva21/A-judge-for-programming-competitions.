# White-box testing, technique: statement coverage
# Tool: unittest (coverage.py for coverage). Function under test: filter_submissions in history.py
# Each test states its input and expected result; run to see the actual result.

import unittest
from mak80.submissionhistory import filter_submissions, _is_number, VERDICTS, REQUIRED_KEYS


def sub(sid, team="red", problem="A", minute=10, verdict="Accepted"):
    return {"id": sid, "team": team, "problem": problem, "minute": minute, "verdict": verdict}


class TestStatementCoverage(unittest.TestCase):
    def test_constants_are_defined(self):
        self.assertEqual(len(VERDICTS), 6)
        self.assertEqual(REQUIRED_KEYS, ("id", "team", "problem", "minute", "verdict"))

    def test_is_number_statement(self):
        self.assertTrue(_is_number(3))

    def test_submissions_not_a_list_statement(self):
        self.assertEqual(filter_submissions("x"), (False, "Invalid submissions"))

    def test_submission_not_a_dict_statement(self):
        self.assertEqual(filter_submissions([1]), (False, "Invalid submission"))

    def test_submission_team_type_statement(self):
        self.assertEqual(filter_submissions([sub(1, team=3)]), (False, "Invalid submission"))

    def test_submission_minute_statement(self):
        self.assertEqual(filter_submissions([sub(1, minute=-1)]), (False, "Invalid submission"))

    def test_submission_verdict_statement(self):
        self.assertEqual(filter_submissions([sub(1, verdict="Nope")]), (False, "Invalid submission"))

    def test_team_filter_statement(self):
        self.assertEqual(filter_submissions([sub(1)], team=""), (False, "Invalid filter"))

    def test_verdict_filter_statement(self):
        self.assertEqual(filter_submissions([sub(1)], verdict="Nope"), (False, "Invalid verdict"))

    def test_time_value_statement(self):
        self.assertEqual(filter_submissions([sub(1)], start_minute=-1), (False, "Invalid time range"))

    def test_time_order_statement(self):
        self.assertEqual(filter_submissions([sub(1)], start_minute=5, end_minute=1), (False, "Invalid time range"))

    def test_order_statement(self):
        self.assertEqual(filter_submissions([sub(1)], newest_first=1), (False, "Invalid order"))

    def test_skip_by_team_statement(self):
        self.assertEqual(filter_submissions([sub(1)], team="blue"), (True, []))

    def test_skip_by_problem_statement(self):
        self.assertEqual(filter_submissions([sub(1)], problem="B"), (True, []))

    def test_skip_by_verdict_statement(self):
        self.assertEqual(filter_submissions([sub(1)], verdict="Runtime Error"), (True, []))

    def test_skip_by_start_statement(self):
        self.assertEqual(filter_submissions([sub(1, minute=5)], start_minute=6), (True, []))

    def test_skip_by_end_statement(self):
        self.assertEqual(filter_submissions([sub(1, minute=5)], end_minute=4), (True, []))

    def test_append_and_return_statement(self):
        ok, result = filter_submissions([sub(1)])
        self.assertTrue(ok)
        self.assertEqual(result, [sub(1)])


if __name__ == "__main__":
    unittest.main()
