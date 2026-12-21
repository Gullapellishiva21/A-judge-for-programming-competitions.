# White-box testing, technique: condition coverage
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


class TestConditionCoverage(unittest.TestCase):
    def test_dict_check_first_condition_true(self):
        self.assertEqual(get_contest_analytics([None]), (False, "Invalid submission"))

    def test_dict_check_first_false_second_true(self):
        self.assertEqual(get_contest_analytics([{"id": 1}]), (False, "Invalid submission"))

    def test_dict_check_both_false(self):
        self.assertTrue(get_contest_analytics([sub()])[0])

    def test_team_type_true(self):
        self.assertEqual(get_contest_analytics([sub(team=1)]), (False, "Invalid submission"))

    def test_team_type_false_blank_true(self):
        self.assertEqual(get_contest_analytics([sub(team="   ")]), (False, "Invalid submission"))

    def test_team_both_false(self):
        self.assertTrue(get_contest_analytics([sub(team="a")])[0])

    def test_problem_type_true(self):
        self.assertEqual(get_contest_analytics([sub(problem=1)]), (False, "Invalid submission"))

    def test_problem_type_false_blank_true(self):
        self.assertEqual(get_contest_analytics([sub(problem="")]), (False, "Invalid submission"))

    def test_problem_both_false(self):
        self.assertTrue(get_contest_analytics([sub(problem="b")])[0])

    def test_minute_not_number_true(self):
        self.assertEqual(get_contest_analytics([sub(minute="1")]), (False, "Invalid submission"))

    def test_minute_number_negative_true(self):
        self.assertEqual(get_contest_analytics([sub(minute=-5)]), (False, "Invalid submission"))

    def test_minute_number_not_negative(self):
        self.assertTrue(get_contest_analytics([sub(minute=0)])[0])

    def test_verdict_type_true(self):
        self.assertEqual(get_contest_analytics([sub(verdict=5)]), (False, "Invalid submission"))

    def test_verdict_type_false_blank_true(self):
        self.assertEqual(get_contest_analytics([sub(verdict="  ")]), (False, "Invalid submission"))

    def test_verdict_both_false(self):
        self.assertTrue(get_contest_analytics([sub(verdict="x")])[0])

    def test_first_solve_none_true(self):
        data = ok([sub(minute=9)])
        self.assertEqual(data["problems"]["A"]["first_solve_minute"], 9)

    def test_first_solve_none_false_smaller_true(self):
        data = ok([sub(1, minute=9), sub(2, "b", minute=2)])
        self.assertEqual(data["problems"]["A"]["first_solve_minute"], 2)

    def test_first_solve_none_false_smaller_false(self):
        data = ok([sub(1, minute=2), sub(2, "b", minute=9)])
        self.assertEqual(data["problems"]["A"]["first_solve_minute"], 2)

    def test_first_solve_equal_minute(self):
        data = ok([sub(1, minute=4), sub(2, "b", minute=4)])
        self.assertEqual(data["problems"]["A"]["first_solve_minute"], 4)

    def test_is_number_int_true(self):
        self.assertTrue(_is_number(1))

    def test_is_number_float_true(self):
        self.assertTrue(_is_number(1.5))

    def test_is_number_type_false(self):
        self.assertFalse(_is_number("1"))

    def test_is_number_bool_false(self):
        self.assertFalse(_is_number(False))

    def test_rate_total_zero(self):
        self.assertEqual(_rate(0, 0), 0.0)

    def test_rate_total_not_zero(self):
        self.assertEqual(_rate(2, 3), 66.67)


    def test_list_check_true(self):
        self.assertEqual(get_contest_analytics(None), (False, "Invalid submissions"))


if __name__ == "__main__":
    unittest.main()
