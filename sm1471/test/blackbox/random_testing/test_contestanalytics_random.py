# Black-box testing, technique: random testing
# Tool: unittest (coverage.py for coverage). Function under test: get_contest_analytics in contestanalytics.py
# Each test states its input and expected result; run to see the actual result.

import random
import unittest
from sm1471.contestanalytics import get_contest_analytics


def sub(id=1, team="red", problem="A", minute=10, verdict="AC"):
    return {"id": id, "team": team, "problem": problem, "minute": minute, "verdict": verdict}


def ok(subs):
    result = get_contest_analytics(subs)
    assert result[0] is True, result
    return result[1]


VERDICTS = ["AC", "WA", "TLE", "RE", "CE"]


def random_submissions(rng, count):
    return [
        sub(i, rng.choice(["red", "blue", "green", "gold"]), rng.choice(["A", "B", "C", "D"]),
            rng.randint(0, 300), rng.choice(VERDICTS))
        for i in range(count)
    ]


class TestRandom(unittest.TestCase):
    def setUp(self):
        self.rng = random.Random(7095)

    def test_totals_match_input(self):
        for _ in range(200):
            subs = random_submissions(self.rng, self.rng.randint(0, 40))
            data = ok(subs)
            self.assertEqual(data["total_submissions"], len(subs))
            self.assertEqual(sum(data["verdicts"].values()), len(subs))

    def test_accepted_never_more_than_total(self):
        for _ in range(200):
            data = ok(random_submissions(self.rng, self.rng.randint(0, 40)))
            self.assertLessEqual(data["accepted_submissions"], data["total_submissions"])

    def test_problem_counts_add_up(self):
        for _ in range(200):
            subs = random_submissions(self.rng, self.rng.randint(0, 40))
            data = ok(subs)
            self.assertEqual(sum(p["submissions"] for p in data["problems"].values()), len(subs))
            self.assertEqual(sum(p["accepted"] for p in data["problems"].values()), data["accepted_submissions"])

    def test_rates_between_0_and_100(self):
        for _ in range(200):
            data = ok(random_submissions(self.rng, self.rng.randint(0, 40)))
            self.assertTrue(0.0 <= data["acceptance_rate"] <= 100.0)
            for p in data["problems"].values():
                self.assertTrue(0.0 <= p["acceptance_rate"] <= 100.0)

    def test_order_of_input_does_not_matter(self):
        for _ in range(200):
            subs = random_submissions(self.rng, self.rng.randint(0, 40))
            shuffled = list(subs)
            self.rng.shuffle(shuffled)
            self.assertEqual(ok(subs), ok(shuffled))

    def test_first_solve_is_smallest_accepted_minute(self):
        for _ in range(200):
            subs = random_submissions(self.rng, self.rng.randint(1, 40))
            data = ok(subs)
            for name, p in data["problems"].items():
                minutes = [s["minute"] for s in subs if s["problem"] == name and s["verdict"] == "AC"]
                self.assertEqual(p["first_solve_minute"], min(minutes) if minutes else None)

    def test_teams_count(self):
        for _ in range(200):
            subs = random_submissions(self.rng, self.rng.randint(0, 40))
            self.assertEqual(ok(subs)["teams"], len({s["team"] for s in subs}))

    def test_teams_solved_matches(self):
        for _ in range(200):
            subs = random_submissions(self.rng, self.rng.randint(1, 40))
            data = ok(subs)
            for name, p in data["problems"].items():
                solved = {s["team"] for s in subs if s["problem"] == name and s["verdict"] == "AC"}
                self.assertEqual(p["teams_solved"], len(solved))

    def test_easiest_has_highest_rate(self):
        for _ in range(200):
            data = ok(random_submissions(self.rng, self.rng.randint(1, 40)))
            rates = {n: p["acceptance_rate"] for n, p in data["problems"].items()}
            self.assertEqual(rates[data["easiest_problem"]], max(rates.values()))
            self.assertEqual(rates[data["hardest_problem"]], min(rates.values()))

    def test_input_never_changed(self):
        for _ in range(100):
            subs = random_submissions(self.rng, self.rng.randint(0, 30))
            copy = [dict(s) for s in subs]
            ok(subs)
            self.assertEqual(subs, copy)

    def test_random_invalid_element_rejected(self):
        for _ in range(200):
            subs = random_submissions(self.rng, self.rng.randint(1, 20))
            bad = self.rng.choice([
                lambda s: s.pop("team"), lambda s: s.update(team=""), lambda s: s.update(problem=3),
                lambda s: s.update(minute=-1), lambda s: s.update(minute="1"), lambda s: s.update(verdict=None),
            ])
            bad(self.rng.choice(subs))
            self.assertEqual(get_contest_analytics(subs), (False, "Invalid submission"))


    def test_random_non_list_rejected(self):
        for value in (None, 0, 1.5, "abc", {"id": 1}, (1, 2)):
            self.assertEqual(get_contest_analytics(value), (False, "Invalid submissions"))


if __name__ == "__main__":
    unittest.main()
