# Black-box testing, technique: boundary value analysis
# Tool: unittest (coverage.py for coverage). Function under test: filter_submissions in history.py
# Each test states its input and expected result; run to see the actual result.

import unittest
from mak80.submissionhistory import filter_submissions


def sub(sid, team, problem, minute, verdict="Accepted"):
    return {"id": sid, "team": team, "problem": problem, "minute": minute, "verdict": verdict}


S = [sub(1, "t", "A", 0), sub(2, "t", "A", 10), sub(3, "t", "A", 20)]


def ids(result):
    return [s["id"] for s in result[1]]


class TestBoundaryValue(unittest.TestCase):
    def test_minute_zero_is_valid(self):
        self.assertEqual(ids(filter_submissions([sub(1, "t", "A", 0)])), [1])

    def test_minute_minus_one_is_invalid(self):
        self.assertEqual(filter_submissions([sub(1, "t", "A", -1)]), (False, "Invalid submission"))

    def test_minute_just_above_zero(self):
        self.assertEqual(ids(filter_submissions([sub(1, "t", "A", 0.5)])), [1])

    def test_minute_negative_fraction(self):
        self.assertEqual(filter_submissions([sub(1, "t", "A", -0.5)]), (False, "Invalid submission"))

    def test_minute_true_is_invalid(self):
        self.assertEqual(filter_submissions([sub(1, "t", "A", True)]), (False, "Invalid submission"))

    def test_minute_false_is_invalid(self):
        self.assertEqual(filter_submissions([sub(1, "t", "A", False)]), (False, "Invalid submission"))

    def test_start_equal_to_first_minute(self):
        self.assertEqual(ids(filter_submissions(S, start_minute=0)), [1, 2, 3])

    def test_start_just_after_first_minute(self):
        self.assertEqual(ids(filter_submissions(S, start_minute=1)), [2, 3])

    def test_start_equal_to_last_minute(self):
        self.assertEqual(ids(filter_submissions(S, start_minute=20)), [3])

    def test_start_just_after_last_minute(self):
        self.assertEqual(filter_submissions(S, start_minute=21), (True, []))

    def test_end_equal_to_last_minute(self):
        self.assertEqual(ids(filter_submissions(S, end_minute=20)), [1, 2, 3])

    def test_end_just_before_last_minute(self):
        self.assertEqual(ids(filter_submissions(S, end_minute=19)), [1, 2])

    def test_end_equal_to_first_minute(self):
        self.assertEqual(ids(filter_submissions(S, end_minute=0)), [1])

    def test_end_just_before_first_minute_is_invalid_when_negative(self):
        self.assertEqual(filter_submissions(S, end_minute=-1), (False, "Invalid time range"))

    def test_start_zero_is_valid(self):
        self.assertTrue(filter_submissions(S, start_minute=0)[0])

    def test_start_minus_one_is_invalid(self):
        self.assertEqual(filter_submissions(S, start_minute=-1), (False, "Invalid time range"))

    def test_start_equal_to_end_includes_that_minute(self):
        self.assertEqual(ids(filter_submissions(S, start_minute=10, end_minute=10)), [2])

    def test_start_equal_to_end_with_no_submission(self):
        self.assertEqual(filter_submissions(S, start_minute=11, end_minute=11), (True, []))

    def test_start_one_more_than_end_is_invalid(self):
        self.assertEqual(filter_submissions(S, start_minute=11, end_minute=10), (False, "Invalid time range"))

    def test_start_just_less_than_end(self):
        self.assertEqual(ids(filter_submissions(S, start_minute=9, end_minute=10)), [2])

    def test_fractional_range(self):
        self.assertEqual(ids(filter_submissions(S, start_minute=9.5, end_minute=10.5)), [2])

    def test_bool_start_is_invalid(self):
        self.assertEqual(filter_submissions(S, start_minute=True), (False, "Invalid time range"))

    def test_bool_end_is_invalid(self):
        self.assertEqual(filter_submissions(S, end_minute=False), (False, "Invalid time range"))

    def test_one_submission_list(self):
        self.assertEqual(ids(filter_submissions([sub(1, "t", "A", 5)])), [1])

    def test_two_submissions_same_minute_keep_input_order(self):
        s = [sub(1, "t", "A", 5), sub(2, "t", "A", 5)]
        self.assertEqual(ids(filter_submissions(s)), [1, 2])

    def test_two_submissions_same_minute_newest_first_keep_input_order(self):
        s = [sub(1, "t", "A", 5), sub(2, "t", "A", 5)]
        self.assertEqual(ids(filter_submissions(s, newest_first=True)), [1, 2])

    def test_team_filter_one_character(self):
        self.assertEqual(ids(filter_submissions(S, team="t")), [1, 2, 3])

    def test_team_filter_single_space_is_blank(self):
        self.assertEqual(filter_submissions(S, team=" "), (False, "Invalid filter"))

    def test_team_filter_with_space_and_letter(self):
        self.assertEqual(ids(filter_submissions(S, team=" t")), [1, 2, 3])

    def test_large_minute(self):
        self.assertEqual(ids(filter_submissions([sub(1, "t", "A", 10 ** 9)], start_minute=10 ** 9)), [1])


if __name__ == "__main__":
    unittest.main()
