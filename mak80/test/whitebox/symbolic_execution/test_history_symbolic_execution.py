# White-box testing, technique: symbolic execution and concolic testing
# Tool: unittest (coverage.py for coverage). Function under test: filter_submissions in history.py
# Each test states its input and expected result; run to see the actual result.

import unittest
from mak80.submissionhistory import filter_submissions


def sub(sid, team="red", problem="A", minute=10, verdict="Accepted"):
    return {"id": sid, "team": team, "problem": problem, "minute": minute, "verdict": verdict}


class TestSymbolicExecution(unittest.TestCase):
    def test_P1_submissions_not_a_list(self):
        self.assertEqual(filter_submissions(5), (False, "Invalid submissions"))

    def test_P2a_an_entry_is_not_a_dict(self):
        self.assertEqual(filter_submissions([3]), (False, "Invalid submission"))

    def test_P2b_an_entry_lacks_a_key(self):
        self.assertEqual(filter_submissions([{"id": 1}]), (False, "Invalid submission"))

    def test_P3a_team_is_not_a_string(self):
        self.assertEqual(filter_submissions([sub(1, team=7)]), (False, "Invalid submission"))

    def test_P3b_problem_is_not_a_string(self):
        self.assertEqual(filter_submissions([sub(1, problem=7)]), (False, "Invalid submission"))

    def test_P4a_minute_is_not_a_number(self):
        self.assertEqual(filter_submissions([sub(1, minute="7")]), (False, "Invalid submission"))

    def test_P4b_minute_is_negative(self):
        self.assertEqual(filter_submissions([sub(1, minute=-7)]), (False, "Invalid submission"))

    def test_P5_verdict_not_allowed(self):
        self.assertEqual(filter_submissions([sub(1, verdict="Nope")]), (False, "Invalid submission"))

    def test_P6a_team_filter_not_a_string(self):
        self.assertEqual(filter_submissions([], team=1), (False, "Invalid filter"))

    def test_P6b_team_filter_blank(self):
        self.assertEqual(filter_submissions([], team=" "), (False, "Invalid filter"))

    def test_P6c_problem_filter_not_a_string(self):
        self.assertEqual(filter_submissions([], problem=1), (False, "Invalid filter"))

    def test_P6d_problem_filter_blank(self):
        self.assertEqual(filter_submissions([], problem=""), (False, "Invalid filter"))

    def test_P7_verdict_filter_not_allowed(self):
        self.assertEqual(filter_submissions([], verdict="Nope"), (False, "Invalid verdict"))

    def test_P8a_start_not_a_number(self):
        self.assertEqual(filter_submissions([], start_minute="1"), (False, "Invalid time range"))

    def test_P8b_start_negative(self):
        self.assertEqual(filter_submissions([], start_minute=-1), (False, "Invalid time range"))

    def test_P8c_end_not_a_number(self):
        self.assertEqual(filter_submissions([], end_minute="1"), (False, "Invalid time range"))

    def test_P8d_end_negative(self):
        self.assertEqual(filter_submissions([], end_minute=-1), (False, "Invalid time range"))

    def test_P9_start_greater_than_end(self):
        self.assertEqual(filter_submissions([], start_minute=5, end_minute=4), (False, "Invalid time range"))

    def test_P10_newest_first_not_a_bool(self):
        self.assertEqual(filter_submissions([], newest_first="yes"), (False, "Invalid order"))

    def test_P11_empty_list_no_filters(self):
        self.assertEqual(filter_submissions([]), (True, []))

    def test_P12_team_filter_removes_entry(self):
        self.assertEqual(filter_submissions([sub(1)], team="blue"), (True, []))

    def test_P13_problem_filter_removes_entry(self):
        self.assertEqual(filter_submissions([sub(1)], problem="B"), (True, []))

    def test_P14_verdict_filter_removes_entry(self):
        self.assertEqual(filter_submissions([sub(1)], verdict="Runtime Error"), (True, []))

    def test_P15_start_filter_removes_entry(self):
        self.assertEqual(filter_submissions([sub(1, minute=5)], start_minute=6), (True, []))

    def test_P16_end_filter_removes_entry(self):
        self.assertEqual(filter_submissions([sub(1, minute=5)], end_minute=4), (True, []))

    def test_P17_entry_passes_every_filter(self):
        r = filter_submissions([sub(1, minute=5)], "RED", "a", "Accepted", 5, 5)
        self.assertEqual(r, (True, [sub(1, minute=5)]))

    def test_P18_sorted_oldest_first(self):
        r = filter_submissions([sub(1, minute=9), sub(2, minute=2)])
        self.assertEqual([s["id"] for s in r[1]], [2, 1])

    def test_P19_sorted_newest_first(self):
        r = filter_submissions([sub(1, minute=9), sub(2, minute=2)], newest_first=True)
        self.assertEqual([s["id"] for s in r[1]], [1, 2])

    def test_concolic_run_1_concrete_input(self):
        subs = [sub(1, minute=4), sub(2, team="blue", minute=8)]
        self.assertEqual([s["id"] for s in filter_submissions(subs, team="red")[1]], [1])

    def test_concolic_run_2_negate_team_condition(self):
        subs = [sub(1, minute=4), sub(2, team="blue", minute=8)]
        self.assertEqual([s["id"] for s in filter_submissions(subs, team="blue")[1]], [2])

    def test_concolic_run_3_negate_start_condition(self):
        subs = [sub(1, minute=4), sub(2, team="blue", minute=8)]
        self.assertEqual(filter_submissions(subs, team="red", start_minute=5), (True, []))

    def test_concolic_run_4_negate_valid_range(self):
        subs = [sub(1, minute=4)]
        self.assertEqual(filter_submissions(subs, start_minute=5, end_minute=4), (False, "Invalid time range"))


if __name__ == "__main__":
    unittest.main()
