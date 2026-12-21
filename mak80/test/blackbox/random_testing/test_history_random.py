# Black-box testing, technique: random testing
# Tool: unittest (coverage.py for coverage). Function under test: filter_submissions in history.py
# Each test states its input and expected result; run to see the actual result.

import random
import unittest
from mak80.submissionhistory import filter_submissions, VERDICTS

TEAMS = ["red", "blue", "green", "Gold", "silver"]
PROBLEMS = ["A", "B", "C", "D"]


def random_submissions(rng):
    n = rng.randint(0, 25)
    return [
        {
            "id": i,
            "team": rng.choice(TEAMS),
            "problem": rng.choice(PROBLEMS),
            "minute": rng.randint(0, 100),
            "verdict": rng.choice(VERDICTS),
        }
        for i in range(n)
    ]


def random_filters(rng):
    f = {}
    if rng.random() < 0.5:
        f["team"] = rng.choice(TEAMS).upper()
    if rng.random() < 0.5:
        f["problem"] = rng.choice(PROBLEMS).lower()
    if rng.random() < 0.5:
        f["verdict"] = rng.choice(VERDICTS)
    if rng.random() < 0.5:
        a = rng.randint(0, 100)
        b = rng.randint(a, 100)
        f["start_minute"] = a
        f["end_minute"] = b
    f["newest_first"] = rng.random() < 0.5
    return f


def reference(subs, f):
    out = []
    for s in subs:
        if "team" in f and s["team"].lower() != f["team"].lower():
            continue
        if "problem" in f and s["problem"].lower() != f["problem"].lower():
            continue
        if "verdict" in f and s["verdict"] != f["verdict"]:
            continue
        if "start_minute" in f and s["minute"] < f["start_minute"]:
            continue
        if "end_minute" in f and s["minute"] > f["end_minute"]:
            continue
        out.append(s)
    return sorted(out, key=lambda x: x["minute"], reverse=f["newest_first"])


class TestRandom(unittest.TestCase):
    def check_seed(self, seed, rounds=60):
        rng = random.Random(seed)
        for _ in range(rounds):
            subs = random_submissions(rng)
            f = random_filters(rng)
            ok, result = filter_submissions(subs, **f)
            self.assertTrue(ok)
            self.assertEqual(result, reference(subs, f))

    def test_seed_1(self):
        self.check_seed(1)

    def test_seed_2(self):
        self.check_seed(2)

    def test_seed_3(self):
        self.check_seed(3)

    def test_seed_4(self):
        self.check_seed(4)

    def test_seed_5(self):
        self.check_seed(5)

    def test_seed_42(self):
        self.check_seed(42)

    def test_seed_100(self):
        self.check_seed(100)

    def test_seed_2026(self):
        self.check_seed(2026)

    def test_result_is_sorted(self):
        rng = random.Random(7)
        for _ in range(80):
            subs = random_submissions(rng)
            ok, result = filter_submissions(subs)
            minutes = [s["minute"] for s in result]
            self.assertEqual(minutes, sorted(minutes))

    def test_newest_first_is_sorted_descending(self):
        rng = random.Random(8)
        for _ in range(80):
            subs = random_submissions(rng)
            ok, result = filter_submissions(subs, newest_first=True)
            minutes = [s["minute"] for s in result]
            self.assertEqual(minutes, sorted(minutes, reverse=True))

    def test_filtering_never_adds_submissions(self):
        rng = random.Random(9)
        for _ in range(80):
            subs = random_submissions(rng)
            f = random_filters(rng)
            ok, result = filter_submissions(subs, **f)
            self.assertLessEqual(len(result), len(subs))

    def test_no_filter_keeps_every_submission(self):
        rng = random.Random(10)
        for _ in range(80):
            subs = random_submissions(rng)
            ok, result = filter_submissions(subs)
            self.assertEqual(sorted(s["id"] for s in result), sorted(s["id"] for s in subs))

    def test_random_wrong_types_for_submissions(self):
        rng = random.Random(11)
        junk = [None, 5, 2.5, "text", {"a": 1}, (1, 2), True]
        for _ in range(30):
            self.assertEqual(filter_submissions(rng.choice(junk)), (False, "Invalid submissions"))

    def test_random_unknown_verdict_filters(self):
        rng = random.Random(12)
        for _ in range(30):
            bad = "".join(rng.choice("xyz") for _ in range(rng.randint(1, 6)))
            self.assertEqual(filter_submissions([], verdict=bad), (False, "Invalid verdict"))

    def test_random_reversed_ranges(self):
        rng = random.Random(13)
        for _ in range(30):
            b = rng.randint(0, 99)
            a = rng.randint(b + 1, 100)
            self.assertEqual(filter_submissions([], start_minute=a, end_minute=b), (False, "Invalid time range"))


if __name__ == "__main__":
    unittest.main()
