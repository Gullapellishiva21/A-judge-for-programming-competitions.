# White-box testing, technique: condition coverage
# Tool: unittest (coverage.py for coverage). Function under test: filter_submissions in history.py
# Each test states its input and expected result; run to see the actual result.

import unittest
from mak80.submissionhistory import filter_submissions, _is_number


def sub(sid, team="red", problem="A", minute=10, verdict="Accepted"):
    return {"id": sid, "team": team, "problem": problem, "minute": minute, "verdict": verdict}


class TestConditionCoverage(unittest.TestCase):
    def test_c_isinstance_number_true(self):
        self.assertTrue(_is_number(5))

    def test_c_isinstance_number_false(self):
        self.assertFalse(_is_number(None))

    def test_c_not_bool_true(self):
        self.assertTrue(_is_number(2.5))

    def test_c_not_bool_false(self):
        self.assertFalse(_is_number(False))

    def test_c_submissions_is_list_true(self):
        self.assertEqual(filter_submissions([]), (True, []))

    def test_c_submissions_is_list_false(self):
        self.assertEqual(filter_submissions(()), (False, "Invalid submissions"))

    def test_c_is_dict_true(self):
        self.assertTrue(filter_submissions([sub(1)])[0])

    def test_c_is_dict_false(self):
        self.assertEqual(filter_submissions([[1]]), (False, "Invalid submission"))

    def test_c_all_keys_true(self):
        self.assertTrue(filter_submissions([sub(1)])[0])

    def test_c_all_keys_false(self):
        s = sub(1)
        del s["minute"]
        self.assertEqual(filter_submissions([s]), (False, "Invalid submission"))

    def test_c_team_is_str_true(self):
        self.assertTrue(filter_submissions([sub(1, team="x")])[0])

    def test_c_team_is_str_false_problem_str_true(self):
        self.assertEqual(filter_submissions([sub(1, team=None)]), (False, "Invalid submission"))

    def test_c_team_str_true_problem_is_str_false(self):
        self.assertEqual(filter_submissions([sub(1, problem=None)]), (False, "Invalid submission"))

    def test_c_minute_is_number_true_and_not_negative(self):
        self.assertTrue(filter_submissions([sub(1, minute=0)])[0])

    def test_c_minute_is_number_false(self):
        self.assertEqual(filter_submissions([sub(1, minute=None)]), (False, "Invalid submission"))

    def test_c_minute_is_number_true_negative_true(self):
        self.assertEqual(filter_submissions([sub(1, minute=-0.1)]), (False, "Invalid submission"))

    def test_c_verdict_in_list_true(self):
        self.assertTrue(filter_submissions([sub(1, verdict="Compile Error")])[0])

    def test_c_verdict_in_list_false(self):
        self.assertEqual(filter_submissions([sub(1, verdict="")]), (False, "Invalid submission"))

    def test_c_filter_is_not_none_false(self):
        self.assertTrue(filter_submissions([sub(1)], team=None)[0])

    def test_c_filter_not_none_true_str_true_nonblank_true(self):
        self.assertTrue(filter_submissions([sub(1)], team="red")[0])

    def test_c_filter_not_none_true_not_str(self):
        self.assertEqual(filter_submissions([sub(1)], team=1.5), (False, "Invalid filter"))

    def test_c_filter_not_none_true_str_true_blank(self):
        self.assertEqual(filter_submissions([sub(1)], team="\t"), (False, "Invalid filter"))

    def test_c_problem_filter_not_none_false(self):
        self.assertTrue(filter_submissions([sub(1)], problem=None)[0])

    def test_c_problem_filter_not_str(self):
        self.assertEqual(filter_submissions([sub(1)], problem=0), (False, "Invalid filter"))

    def test_c_problem_filter_blank(self):
        self.assertEqual(filter_submissions([sub(1)], problem=""), (False, "Invalid filter"))

    def test_c_verdict_filter_not_none_false(self):
        self.assertTrue(filter_submissions([sub(1)], verdict=None)[0])

    def test_c_verdict_filter_not_none_true_in_list_true(self):
        self.assertTrue(filter_submissions([sub(1)], verdict="Wrong Answer")[0])

    def test_c_verdict_filter_not_none_true_in_list_false(self):
        self.assertEqual(filter_submissions([sub(1)], verdict=5), (False, "Invalid verdict"))

    def test_c_start_not_none_false(self):
        self.assertTrue(filter_submissions([sub(1)], start_minute=None)[0])

    def test_c_start_not_none_true_number_false(self):
        self.assertEqual(filter_submissions([sub(1)], start_minute="1"), (False, "Invalid time range"))

    def test_c_start_not_none_true_number_true_negative_true(self):
        self.assertEqual(filter_submissions([sub(1)], start_minute=-1), (False, "Invalid time range"))

    def test_c_start_not_none_true_number_true_negative_false(self):
        self.assertTrue(filter_submissions([sub(1)], start_minute=0)[0])

    def test_c_end_not_none_false(self):
        self.assertTrue(filter_submissions([sub(1)], end_minute=None)[0])

    def test_c_end_number_false(self):
        self.assertEqual(filter_submissions([sub(1)], end_minute=[1]), (False, "Invalid time range"))

    def test_c_end_negative_true(self):
        self.assertEqual(filter_submissions([sub(1)], end_minute=-3), (False, "Invalid time range"))

    def test_c_start_none_end_given(self):
        self.assertTrue(filter_submissions([sub(1)], end_minute=10)[0])

    def test_c_start_given_end_none(self):
        self.assertTrue(filter_submissions([sub(1)], start_minute=10)[0])

    def test_c_both_given_start_greater_true(self):
        self.assertEqual(filter_submissions([sub(1)], start_minute=3, end_minute=2), (False, "Invalid time range"))

    def test_c_both_given_start_greater_false(self):
        self.assertTrue(filter_submissions([sub(1)], start_minute=2, end_minute=3)[0])

    def test_c_newest_first_is_bool_true(self):
        self.assertTrue(filter_submissions([sub(1)], newest_first=False)[0])

    def test_c_newest_first_is_bool_false(self):
        self.assertEqual(filter_submissions([sub(1)], newest_first=0), (False, "Invalid order"))

    def test_c_team_filter_none_skip_condition(self):
        self.assertEqual(len(filter_submissions([sub(1)])[1]), 1)

    def test_c_team_not_none_and_differs(self):
        self.assertEqual(filter_submissions([sub(1)], team="z"), (True, []))

    def test_c_team_not_none_and_equal(self):
        self.assertEqual(len(filter_submissions([sub(1)], team="RED")[1]), 1)

    def test_c_problem_not_none_and_differs(self):
        self.assertEqual(filter_submissions([sub(1)], problem="Z"), (True, []))

    def test_c_problem_not_none_and_equal(self):
        self.assertEqual(len(filter_submissions([sub(1)], problem="A")[1]), 1)

    def test_c_verdict_not_none_and_differs(self):
        self.assertEqual(filter_submissions([sub(1)], verdict="Runtime Error"), (True, []))

    def test_c_verdict_not_none_and_equal(self):
        self.assertEqual(len(filter_submissions([sub(1)], verdict="Accepted")[1]), 1)

    def test_c_start_not_none_and_minute_less(self):
        self.assertEqual(filter_submissions([sub(1, minute=1)], start_minute=2), (True, []))

    def test_c_start_not_none_and_minute_not_less(self):
        self.assertEqual(len(filter_submissions([sub(1, minute=2)], start_minute=2)[1]), 1)

    def test_c_end_not_none_and_minute_greater(self):
        self.assertEqual(filter_submissions([sub(1, minute=3)], end_minute=2), (True, []))

    def test_c_end_not_none_and_minute_not_greater(self):
        self.assertEqual(len(filter_submissions([sub(1, minute=2)], end_minute=2)[1]), 1)


if __name__ == "__main__":
    unittest.main()
