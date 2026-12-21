# White-box testing, technique: branch coverage
# Tool: unittest (coverage.py for coverage). Function under test: filter_submissions in history.py
# Each test states its input and expected result; run to see the actual result.

import unittest
from mak80.submissionhistory import filter_submissions, _is_number


def sub(sid, team="red", problem="A", minute=10, verdict="Accepted"):
    return {"id": sid, "team": team, "problem": problem, "minute": minute, "verdict": verdict}


class TestBranchCoverage(unittest.TestCase):
    def test_is_number_true_branch(self):
        self.assertTrue(_is_number(1.5))

    def test_is_number_false_branch(self):
        self.assertFalse(_is_number("1"))

    def test_is_number_bool_branch(self):
        self.assertFalse(_is_number(True))

    def test_b1_submissions_not_list_true(self):
        self.assertEqual(filter_submissions(None), (False, "Invalid submissions"))

    def test_b1_submissions_not_list_false(self):
        self.assertTrue(filter_submissions([])[0])

    def test_b2_not_dict_true(self):
        self.assertEqual(filter_submissions(["a"]), (False, "Invalid submission"))

    def test_b2_missing_key_true(self):
        self.assertEqual(filter_submissions([{"id": 1}]), (False, "Invalid submission"))

    def test_b2_false(self):
        self.assertTrue(filter_submissions([sub(1)])[0])

    def test_b3_team_not_str_true(self):
        self.assertEqual(filter_submissions([sub(1, team=1)]), (False, "Invalid submission"))

    def test_b3_problem_not_str_true(self):
        self.assertEqual(filter_submissions([sub(1, problem=1)]), (False, "Invalid submission"))

    def test_b4_minute_not_number_true(self):
        self.assertEqual(filter_submissions([sub(1, minute="1")]), (False, "Invalid submission"))

    def test_b4_minute_negative_true(self):
        self.assertEqual(filter_submissions([sub(1, minute=-2)]), (False, "Invalid submission"))

    def test_b5_verdict_unknown_true(self):
        self.assertEqual(filter_submissions([sub(1, verdict="x")]), (False, "Invalid submission"))

    def test_b6_filter_not_str_true(self):
        self.assertEqual(filter_submissions([sub(1)], problem=5), (False, "Invalid filter"))

    def test_b6_filter_blank_true(self):
        self.assertEqual(filter_submissions([sub(1)], team="  "), (False, "Invalid filter"))

    def test_b6_filter_none_false(self):
        self.assertTrue(filter_submissions([sub(1)], team=None, problem=None)[0])

    def test_b6_filter_valid_false(self):
        self.assertTrue(filter_submissions([sub(1)], team="red", problem="A")[0])

    def test_b7_verdict_filter_bad_true(self):
        self.assertEqual(filter_submissions([sub(1)], verdict="x"), (False, "Invalid verdict"))

    def test_b7_verdict_filter_none_false(self):
        self.assertTrue(filter_submissions([sub(1)], verdict=None)[0])

    def test_b7_verdict_filter_valid_false(self):
        self.assertTrue(filter_submissions([sub(1)], verdict="Accepted")[0])

    def test_b8_time_value_bad_true(self):
        self.assertEqual(filter_submissions([sub(1)], end_minute="9"), (False, "Invalid time range"))

    def test_b8_time_value_negative_true(self):
        self.assertEqual(filter_submissions([sub(1)], start_minute=-5), (False, "Invalid time range"))

    def test_b8_time_value_none_false(self):
        self.assertTrue(filter_submissions([sub(1)], start_minute=None, end_minute=None)[0])

    def test_b8_time_value_valid_false(self):
        self.assertTrue(filter_submissions([sub(1)], start_minute=0, end_minute=20)[0])

    def test_b9_start_after_end_true(self):
        self.assertEqual(filter_submissions([sub(1)], start_minute=9, end_minute=8), (False, "Invalid time range"))

    def test_b9_start_only_false(self):
        self.assertTrue(filter_submissions([sub(1)], start_minute=1)[0])

    def test_b9_end_only_false(self):
        self.assertTrue(filter_submissions([sub(1)], end_minute=20)[0])

    def test_b9_start_before_end_false(self):
        self.assertTrue(filter_submissions([sub(1)], start_minute=1, end_minute=20)[0])

    def test_b10_order_not_bool_true(self):
        self.assertEqual(filter_submissions([sub(1)], newest_first=None), (False, "Invalid order"))

    def test_b10_order_bool_false(self):
        self.assertTrue(filter_submissions([sub(1)], newest_first=True)[0])

    def test_b11_team_mismatch_true(self):
        self.assertEqual(filter_submissions([sub(1)], team="blue"), (True, []))

    def test_b11_team_match_false(self):
        self.assertEqual(len(filter_submissions([sub(1)], team="red")[1]), 1)

    def test_b12_problem_mismatch_true(self):
        self.assertEqual(filter_submissions([sub(1)], problem="Z"), (True, []))

    def test_b12_problem_match_false(self):
        self.assertEqual(len(filter_submissions([sub(1)], problem="a")[1]), 1)

    def test_b13_verdict_mismatch_true(self):
        self.assertEqual(filter_submissions([sub(1)], verdict="Runtime Error"), (True, []))

    def test_b13_verdict_match_false(self):
        self.assertEqual(len(filter_submissions([sub(1)], verdict="Accepted")[1]), 1)

    def test_b14_before_start_true(self):
        self.assertEqual(filter_submissions([sub(1, minute=3)], start_minute=4), (True, []))

    def test_b14_after_start_false(self):
        self.assertEqual(len(filter_submissions([sub(1, minute=5)], start_minute=4)[1]), 1)

    def test_b15_after_end_true(self):
        self.assertEqual(filter_submissions([sub(1, minute=9)], end_minute=8), (True, []))

    def test_b15_before_end_false(self):
        self.assertEqual(len(filter_submissions([sub(1, minute=7)], end_minute=8)[1]), 1)

    def test_b16_sort_ascending(self):
        r = filter_submissions([sub(1, minute=9), sub(2, minute=3)])
        self.assertEqual([s["id"] for s in r[1]], [2, 1])

    def test_b16_sort_descending(self):
        r = filter_submissions([sub(1, minute=9), sub(2, minute=3)], newest_first=True)
        self.assertEqual([s["id"] for s in r[1]], [1, 2])

    def test_loop_zero_iterations(self):
        self.assertEqual(filter_submissions([]), (True, []))

    def test_loop_many_iterations(self):
        self.assertEqual(len(filter_submissions([sub(i) for i in range(5)])[1]), 5)


if __name__ == "__main__":
    unittest.main()
