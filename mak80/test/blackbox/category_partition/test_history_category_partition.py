# Black-box testing, technique: category partition
# Tool: unittest (coverage.py for coverage). Function under test: filter_submissions in history.py
# Each test states its input and expected result; run to see the actual result.

import unittest
from mak80.submissionhistory import filter_submissions, VERDICTS


def sub(sid, team, problem, minute, verdict):
    return {"id": sid, "team": team, "problem": problem, "minute": minute, "verdict": verdict}


DATA = [
    sub(1, "red", "A", 30, "Accepted"),
    sub(2, "red", "A", 10, "Wrong Answer"),
    sub(3, "blue", "B", 20, "Accepted"),
    sub(4, "blue", "A", 40, "Time Limit Exceeded"),
    sub(5, "green", "C", 50, "Runtime Error"),
]


def ids(result):
    return [s["id"] for s in result[1]]


class TestCategoryPartition(unittest.TestCase):
    def test_submissions_none(self):
        self.assertEqual(filter_submissions(None), (False, "Invalid submissions"))

    def test_submissions_int(self):
        self.assertEqual(filter_submissions(5), (False, "Invalid submissions"))

    def test_submissions_string(self):
        self.assertEqual(filter_submissions("abc"), (False, "Invalid submissions"))

    def test_submissions_dict(self):
        self.assertEqual(filter_submissions({"id": 1}), (False, "Invalid submissions"))

    def test_submissions_tuple(self):
        self.assertEqual(filter_submissions((sub(1, "a", "A", 1, "Accepted"),)), (False, "Invalid submissions"))

    def test_submissions_empty_list(self):
        self.assertEqual(filter_submissions([]), (True, []))

    def test_submission_not_a_dict(self):
        self.assertEqual(filter_submissions([5]), (False, "Invalid submission"))

    def test_submission_missing_id(self):
        s = sub(1, "a", "A", 1, "Accepted")
        del s["id"]
        self.assertEqual(filter_submissions([s]), (False, "Invalid submission"))

    def test_submission_missing_team(self):
        s = sub(1, "a", "A", 1, "Accepted")
        del s["team"]
        self.assertEqual(filter_submissions([s]), (False, "Invalid submission"))

    def test_submission_missing_problem(self):
        s = sub(1, "a", "A", 1, "Accepted")
        del s["problem"]
        self.assertEqual(filter_submissions([s]), (False, "Invalid submission"))

    def test_submission_missing_minute(self):
        s = sub(1, "a", "A", 1, "Accepted")
        del s["minute"]
        self.assertEqual(filter_submissions([s]), (False, "Invalid submission"))

    def test_submission_missing_verdict(self):
        s = sub(1, "a", "A", 1, "Accepted")
        del s["verdict"]
        self.assertEqual(filter_submissions([s]), (False, "Invalid submission"))

    def test_submission_team_not_a_string(self):
        self.assertEqual(filter_submissions([sub(1, 5, "A", 1, "Accepted")]), (False, "Invalid submission"))

    def test_submission_problem_not_a_string(self):
        self.assertEqual(filter_submissions([sub(1, "a", None, 1, "Accepted")]), (False, "Invalid submission"))

    def test_submission_minute_not_a_number(self):
        self.assertEqual(filter_submissions([sub(1, "a", "A", "5", "Accepted")]), (False, "Invalid submission"))

    def test_submission_minute_negative(self):
        self.assertEqual(filter_submissions([sub(1, "a", "A", -3, "Accepted")]), (False, "Invalid submission"))

    def test_submission_verdict_unknown(self):
        self.assertEqual(filter_submissions([sub(1, "a", "A", 1, "Maybe")]), (False, "Invalid submission"))

    def test_no_filter_returns_all_sorted_by_minute(self):
        self.assertEqual(ids(filter_submissions(DATA)), [2, 3, 1, 4, 5])

    def test_filter_by_team(self):
        self.assertEqual(ids(filter_submissions(DATA, team="red")), [2, 1])

    def test_filter_by_team_other(self):
        self.assertEqual(ids(filter_submissions(DATA, team="blue")), [3, 4])

    def test_filter_by_problem(self):
        self.assertEqual(ids(filter_submissions(DATA, problem="A")), [2, 1, 4])

    def test_filter_by_verdict(self):
        self.assertEqual(ids(filter_submissions(DATA, verdict="Accepted")), [3, 1])

    def test_filter_by_every_verdict_never_errors(self):
        for v in VERDICTS:
            self.assertTrue(filter_submissions(DATA, verdict=v)[0])

    def test_filter_by_time_range(self):
        self.assertEqual(ids(filter_submissions(DATA, start_minute=15, end_minute=35)), [3, 1])

    def test_filter_start_only(self):
        self.assertEqual(ids(filter_submissions(DATA, start_minute=40)), [4, 5])

    def test_filter_end_only(self):
        self.assertEqual(ids(filter_submissions(DATA, end_minute=20)), [2, 3])

    def test_team_and_problem(self):
        self.assertEqual(ids(filter_submissions(DATA, team="blue", problem="A")), [4])

    def test_team_and_verdict(self):
        self.assertEqual(ids(filter_submissions(DATA, team="red", verdict="Accepted")), [1])

    def test_all_filters_together(self):
        r = filter_submissions(DATA, "red", "A", "Accepted", 20, 40)
        self.assertEqual(ids(r), [1])

    def test_filters_with_no_match(self):
        self.assertEqual(filter_submissions(DATA, team="red", problem="C"), (True, []))

    def test_unknown_team_gives_empty_list(self):
        self.assertEqual(filter_submissions(DATA, team="nobody"), (True, []))

    def test_team_filter_ignores_case(self):
        self.assertEqual(ids(filter_submissions(DATA, team="RED")), [2, 1])

    def test_team_filter_ignores_surrounding_spaces(self):
        self.assertEqual(ids(filter_submissions(DATA, team="  red  ")), [2, 1])

    def test_problem_filter_ignores_case(self):
        self.assertEqual(ids(filter_submissions(DATA, problem="a")), [2, 1, 4])

    def test_team_filter_blank(self):
        self.assertEqual(filter_submissions(DATA, team="   "), (False, "Invalid filter"))

    def test_team_filter_empty(self):
        self.assertEqual(filter_submissions(DATA, team=""), (False, "Invalid filter"))

    def test_team_filter_not_a_string(self):
        self.assertEqual(filter_submissions(DATA, team=5), (False, "Invalid filter"))

    def test_problem_filter_blank(self):
        self.assertEqual(filter_submissions(DATA, problem=" "), (False, "Invalid filter"))

    def test_problem_filter_not_a_string(self):
        self.assertEqual(filter_submissions(DATA, problem=["A"]), (False, "Invalid filter"))

    def test_verdict_filter_unknown(self):
        self.assertEqual(filter_submissions(DATA, verdict="Maybe"), (False, "Invalid verdict"))

    def test_verdict_filter_wrong_case(self):
        self.assertEqual(filter_submissions(DATA, verdict="accepted"), (False, "Invalid verdict"))

    def test_start_minute_not_a_number(self):
        self.assertEqual(filter_submissions(DATA, start_minute="5"), (False, "Invalid time range"))

    def test_end_minute_negative(self):
        self.assertEqual(filter_submissions(DATA, end_minute=-1), (False, "Invalid time range"))

    def test_start_after_end(self):
        self.assertEqual(filter_submissions(DATA, start_minute=30, end_minute=10), (False, "Invalid time range"))

    def test_newest_first(self):
        self.assertEqual(ids(filter_submissions(DATA, newest_first=True)), [5, 4, 1, 3, 2])

    def test_oldest_first_explicit(self):
        self.assertEqual(ids(filter_submissions(DATA, newest_first=False)), [2, 3, 1, 4, 5])

    def test_newest_first_not_a_bool(self):
        self.assertEqual(filter_submissions(DATA, newest_first="yes"), (False, "Invalid order"))

    def test_newest_first_with_filter(self):
        self.assertEqual(ids(filter_submissions(DATA, verdict="Accepted", newest_first=True)), [1, 3])

    def test_original_list_is_not_changed(self):
        before = [dict(s) for s in DATA]
        filter_submissions(DATA, newest_first=True)
        self.assertEqual(DATA, before)

    def test_result_entries_are_copies(self):
        r = filter_submissions(DATA)
        r[1][0]["team"] = "changed"
        self.assertEqual(DATA[1]["team"], "red")


if __name__ == "__main__":
    unittest.main()
