# Black-box testing, technique: boundary value analysis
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


class TestBoundaryValue(unittest.TestCase):
    def test_minute_zero_valid(self):
        self.assertTrue(get_contest_analytics([sub(minute=0)])[0])

    def test_minute_just_below_zero(self):
        self.assertEqual(get_contest_analytics([sub(minute=-1)]), (False, "Invalid submission"))

    def test_minute_tiny_negative(self):
        self.assertEqual(get_contest_analytics([sub(minute=-0.001)]), (False, "Invalid submission"))

    def test_minute_just_above_zero(self):
        self.assertTrue(get_contest_analytics([sub(minute=0.001)])[0])

    def test_minute_large(self):
        data = ok([sub(minute=10 ** 9)])
        self.assertEqual(data["problems"]["A"]["first_solve_minute"], 10 ** 9)

    def test_minute_float_kept(self):
        data = ok([sub(minute=2.5)])
        self.assertEqual(data["problems"]["A"]["first_solve_minute"], 2.5)

    def test_zero_submissions(self):
        self.assertEqual(ok([])["total_submissions"], 0)

    def test_one_submission(self):
        self.assertEqual(ok([sub()])["total_submissions"], 1)

    def test_two_submissions(self):
        self.assertEqual(ok([sub(1), sub(2)])["total_submissions"], 2)

    def test_rate_zero_percent(self):
        self.assertEqual(ok([sub(verdict="WA")])["acceptance_rate"], 0.0)

    def test_rate_one_third(self):
        data = ok([sub(1, verdict="AC"), sub(2, verdict="WA"), sub(3, verdict="WA")])
        self.assertEqual(data["acceptance_rate"], 33.33)

    def test_rate_two_thirds(self):
        data = ok([sub(1, verdict="AC"), sub(2, verdict="AC"), sub(3, verdict="WA")])
        self.assertEqual(data["acceptance_rate"], 66.67)

    def test_rate_half(self):
        data = ok([sub(1, verdict="AC"), sub(2, verdict="WA")])
        self.assertEqual(data["acceptance_rate"], 50.0)

    def test_rate_hundred_percent(self):
        self.assertEqual(ok([sub(1), sub(2)])["acceptance_rate"], 100.0)

    def test_rate_rounds_to_two_places(self):
        subs = [sub(i, verdict="AC" if i == 1 else "WA") for i in range(1, 8)]
        self.assertEqual(ok(subs)["acceptance_rate"], 14.29)

    def test_first_solve_equal_minutes(self):
        data = ok([sub(1, "red", "A", 5, "AC"), sub(2, "blue", "A", 5, "AC")])
        self.assertEqual(data["problems"]["A"]["first_solve_minute"], 5)

    def test_first_solve_picks_smallest(self):
        data = ok([sub(1, "red", "A", 9, "AC"), sub(2, "blue", "A", 3, "AC"), sub(3, "red", "A", 6, "AC")])
        self.assertEqual(data["problems"]["A"]["first_solve_minute"], 3)

    def test_first_solve_at_minute_zero(self):
        data = ok([sub(1, "red", "A", 0, "AC")])
        self.assertEqual(data["problems"]["A"]["first_solve_minute"], 0)

    def test_first_solve_ignores_rejected_earlier(self):
        data = ok([sub(1, "red", "A", 1, "WA"), sub(2, "red", "A", 8, "AC")])
        self.assertEqual(data["problems"]["A"]["first_solve_minute"], 8)

    def test_single_problem_easiest_equals_hardest(self):
        data = ok([sub()])
        self.assertEqual(data["easiest_problem"], data["hardest_problem"])

    def test_one_character_names(self):
        data = ok([sub(team="x", problem="y")])
        self.assertEqual(data["teams"], 1)

    def test_whitespace_only_boundary(self):
        self.assertEqual(get_contest_analytics([sub(team=" ")]), (False, "Invalid submission"))

    def test_single_character_team_valid(self):
        self.assertTrue(get_contest_analytics([sub(team="a")])[0])


    def test_list_type_boundary_not_a_list(self):
        self.assertEqual(get_contest_analytics(()), (False, "Invalid submissions"))

    def test_problem_blank_boundary(self):
        self.assertEqual(get_contest_analytics([sub(problem="")]), (False, "Invalid submission"))

    def test_minute_non_number_boundary(self):
        self.assertEqual(get_contest_analytics([sub(minute=None)]), (False, "Invalid submission"))

    def test_verdict_blank_boundary(self):
        self.assertEqual(get_contest_analytics([sub(verdict="")]), (False, "Invalid submission"))


if __name__ == "__main__":
    unittest.main()
