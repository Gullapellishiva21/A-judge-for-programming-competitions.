# Black-box testing, technique: category partition
# Tool: unittest (coverage.py for coverage). Function under test: get_contest_analytics in contestanalytics.py
# Each test states its input and expected result; run to see the actual result.

import unittest
from sm1471.contestanalytics import get_contest_analytics


def sub(id=1, team="red", problem="A", minute=10, verdict="AC"):
    return {"id": id, "team": team, "problem": problem, "minute": minute, "verdict": verdict}


def ok(subs):
    result = get_contest_analytics(subs)
    assert result[0] is True, result
    return result[1]


class TestCategoryPartition(unittest.TestCase):
    def test_not_a_list_string(self):
        self.assertEqual(get_contest_analytics("abc"), (False, "Invalid submissions"))

    def test_not_a_list_none(self):
        self.assertEqual(get_contest_analytics(None), (False, "Invalid submissions"))

    def test_not_a_list_dict(self):
        self.assertEqual(get_contest_analytics({"id": 1}), (False, "Invalid submissions"))

    def test_not_a_list_tuple(self):
        self.assertEqual(get_contest_analytics((sub(),)), (False, "Invalid submissions"))

    def test_empty_list(self):
        data = ok([])
        self.assertEqual(data["total_submissions"], 0)
        self.assertEqual(data["accepted_submissions"], 0)
        self.assertEqual(data["acceptance_rate"], 0.0)
        self.assertEqual(data["teams"], 0)
        self.assertEqual(data["verdicts"], {})
        self.assertEqual(data["problems"], {})
        self.assertIsNone(data["easiest_problem"])
        self.assertIsNone(data["hardest_problem"])

    def test_element_not_a_dict(self):
        self.assertEqual(get_contest_analytics(["x"]), (False, "Invalid submission"))

    def test_missing_id(self):
        s = sub()
        del s["id"]
        self.assertEqual(get_contest_analytics([s]), (False, "Invalid submission"))

    def test_missing_team(self):
        s = sub()
        del s["team"]
        self.assertEqual(get_contest_analytics([s]), (False, "Invalid submission"))

    def test_missing_problem(self):
        s = sub()
        del s["problem"]
        self.assertEqual(get_contest_analytics([s]), (False, "Invalid submission"))

    def test_missing_minute(self):
        s = sub()
        del s["minute"]
        self.assertEqual(get_contest_analytics([s]), (False, "Invalid submission"))

    def test_missing_verdict(self):
        s = sub()
        del s["verdict"]
        self.assertEqual(get_contest_analytics([s]), (False, "Invalid submission"))

    def test_team_not_string(self):
        self.assertEqual(get_contest_analytics([sub(team=5)]), (False, "Invalid submission"))

    def test_team_blank(self):
        self.assertEqual(get_contest_analytics([sub(team="  ")]), (False, "Invalid submission"))

    def test_problem_not_string(self):
        self.assertEqual(get_contest_analytics([sub(problem=None)]), (False, "Invalid submission"))

    def test_problem_blank(self):
        self.assertEqual(get_contest_analytics([sub(problem="")]), (False, "Invalid submission"))

    def test_minute_string(self):
        self.assertEqual(get_contest_analytics([sub(minute="5")]), (False, "Invalid submission"))

    def test_minute_negative(self):
        self.assertEqual(get_contest_analytics([sub(minute=-3)]), (False, "Invalid submission"))

    def test_minute_boolean(self):
        self.assertEqual(get_contest_analytics([sub(minute=True)]), (False, "Invalid submission"))

    def test_verdict_not_string(self):
        self.assertEqual(get_contest_analytics([sub(verdict=1)]), (False, "Invalid submission"))

    def test_verdict_blank(self):
        self.assertEqual(get_contest_analytics([sub(verdict=" ")]), (False, "Invalid submission"))

    def test_one_valid_accepted(self):
        data = ok([sub()])
        self.assertEqual(data["total_submissions"], 1)
        self.assertEqual(data["accepted_submissions"], 1)
        self.assertEqual(data["acceptance_rate"], 100.0)
        self.assertEqual(data["teams"], 1)
        self.assertEqual(data["verdicts"], {"AC": 1})
        self.assertEqual(data["problems"]["A"], {"submissions": 1, "accepted": 1, "acceptance_rate": 100.0, "first_solve_minute": 10, "teams_solved": 1})

    def test_one_valid_rejected(self):
        data = ok([sub(verdict="WA")])
        self.assertEqual(data["accepted_submissions"], 0)
        self.assertEqual(data["acceptance_rate"], 0.0)
        self.assertIsNone(data["problems"]["A"]["first_solve_minute"])
        self.assertEqual(data["problems"]["A"]["teams_solved"], 0)

    def test_two_problems_two_teams(self):
        data = ok([sub(1, "red", "A", 5, "WA"), sub(2, "red", "A", 9, "AC"), sub(3, "blue", "B", 7, "WA")])
        self.assertEqual(data["total_submissions"], 3)
        self.assertEqual(data["accepted_submissions"], 1)
        self.assertEqual(data["acceptance_rate"], 33.33)
        self.assertEqual(data["teams"], 2)
        self.assertEqual(data["verdicts"], {"AC": 1, "WA": 2})
        self.assertEqual(data["easiest_problem"], "A")
        self.assertEqual(data["hardest_problem"], "B")

    def test_other_verdict_codes_counted(self):
        data = ok([sub(1, verdict="CE"), sub(2, verdict="TLE"), sub(3, verdict="RE")])
        self.assertEqual(data["verdicts"], {"CE": 1, "RE": 1, "TLE": 1})
        self.assertEqual(data["accepted_submissions"], 0)

    def test_two_teams_solve_same_problem(self):
        data = ok([sub(1, "red", "A", 20, "AC"), sub(2, "blue", "A", 15, "AC")])
        self.assertEqual(data["problems"]["A"]["teams_solved"], 2)
        self.assertEqual(data["problems"]["A"]["first_solve_minute"], 15)

    def test_same_team_solves_twice_counts_once(self):
        data = ok([sub(1, "red", "A", 20, "AC"), sub(2, "red", "A", 30, "AC")])
        self.assertEqual(data["problems"]["A"]["teams_solved"], 1)
        self.assertEqual(data["problems"]["A"]["accepted"], 2)

    def test_input_not_changed(self):
        subs = [sub(1, "red", "A", 5, "WA"), sub(2, "red", "A", 9, "AC")]
        copy = [dict(s) for s in subs]
        ok(subs)
        self.assertEqual(subs, copy)

    def test_tie_easiest_is_alphabetical(self):
        data = ok([sub(1, "red", "B", 5, "AC"), sub(2, "red", "A", 6, "AC")])
        self.assertEqual(data["easiest_problem"], "A")
        self.assertEqual(data["hardest_problem"], "A")

    def test_problem_names_case_sensitive(self):
        data = ok([sub(1, problem="a"), sub(2, problem="A")])
        self.assertEqual(sorted(data["problems"]), ["A", "a"])


if __name__ == "__main__":
    unittest.main()
