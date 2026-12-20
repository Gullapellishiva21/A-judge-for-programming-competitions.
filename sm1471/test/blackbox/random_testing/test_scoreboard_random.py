# Black-box testing, technique: random testing
# Tool: unittest (coverage.py for coverage). Function under test: is_frozen and build_scoreboard in scoreboard.py
# Each test states its input and expected result; run to see the actual result.

import random
import unittest
from sm1471.scoreboard import is_frozen, build_scoreboard


def sub(team="red", problem="A", minute=10, verdict="AC"):
    return {"team": team, "problem": problem, "minute": minute, "verdict": verdict}


def row(team, solved, penalty):
    return {"team": team, "solved": solved, "penalty": penalty}


TEAMS = ["red", "blue", "green", "amy"]
PROBLEMS = ["A", "B", "C"]
VERDICT_LIST = ["AC", "WA", "TLE", "RE", "CE"]


def random_submissions(rng, count):
    return [sub(rng.choice(TEAMS), rng.choice(PROBLEMS), rng.randint(0, 120), rng.choice(VERDICT_LIST)) for _ in range(count)]


def reference(subs, hide_from=None):
    ordered = sorted(subs, key=lambda s: (s["minute"], s["verdict"] != "AC"))
    table = {}
    for s in ordered:
        problems = table.setdefault(s["team"], {})
        if hide_from is not None and s["minute"] >= hide_from:
            continue
        p = problems.setdefault(s["problem"], [False, 0, 0])
        if p[0]:
            continue
        if s["verdict"] == "AC":
            p[0], p[2] = True, s["minute"]
        elif s["verdict"] != "CE":
            p[1] += 1
    out = []
    for team, problems in table.items():
        solved = [p for p in problems.values() if p[0]]
        out.append((team, len(solved), sum(p[2] + 20 * p[1] for p in solved)))
    out.sort(key=lambda r: (-r[1], r[2], r[0]))
    return [row(*r) for r in out]


class TestRandomScoreboards(unittest.TestCase):
    def test_matches_reference_without_freeze(self):
        rng = random.Random(1501)
        for _ in range(300):
            subs = random_submissions(rng, rng.randint(0, 25))
            self.assertEqual(build_scoreboard(subs, 200), (True, reference(subs)))

    def test_matches_reference_with_freeze_for_participant(self):
        rng = random.Random(1502)
        for _ in range(300):
            subs = random_submissions(rng, rng.randint(0, 25))
            freeze = rng.randint(0, 120)
            self.assertEqual(build_scoreboard(subs, 200, freeze), (True, reference(subs, freeze)))

    def test_admin_ignores_freeze(self):
        rng = random.Random(1503)
        for _ in range(300):
            subs = random_submissions(rng, rng.randint(0, 25))
            self.assertEqual(build_scoreboard(subs, 200, rng.randint(0, 120), "admin"), (True, reference(subs)))

    def test_before_freeze_everyone_sees_everything(self):
        rng = random.Random(1504)
        for _ in range(200):
            subs = random_submissions(rng, rng.randint(0, 25))
            freeze = rng.randint(1, 120)
            current = rng.randint(0, freeze - 1)
            self.assertEqual(build_scoreboard(subs, current, freeze), (True, reference(subs)))

    def test_order_of_input_does_not_matter(self):
        rng = random.Random(1505)
        for _ in range(200):
            subs = random_submissions(rng, rng.randint(0, 20))
            shuffled = list(subs)
            rng.shuffle(shuffled)
            self.assertEqual(build_scoreboard(subs, 200, 60), build_scoreboard(shuffled, 200, 60))

    def test_rows_are_sorted_correctly(self):
        rng = random.Random(1506)
        for _ in range(200):
            rows = build_scoreboard(random_submissions(rng, rng.randint(0, 30)), 200)[1]
            keys = [(-r["solved"], r["penalty"], r["team"]) for r in rows]
            self.assertEqual(keys, sorted(keys))

    def test_input_never_modified(self):
        rng = random.Random(1507)
        for _ in range(200):
            subs = random_submissions(rng, rng.randint(0, 15))
            copy = [dict(s) for s in subs]
            build_scoreboard(subs, 200, 60)
            self.assertEqual(subs, copy)

    def test_garbage_gives_known_error(self):
        rng = random.Random(1508)
        junk = [None, 0, -3, 7, 2.5, "", "abc", [], [1], {}, {"team": "a"}, True]
        known = {"Invalid submissions", "Invalid submission", "Invalid verdict", "Invalid role",
                 "Invalid current minute", "Invalid freeze minute"}
        for _ in range(500):
            result = build_scoreboard(rng.choice(junk), rng.choice(junk), rng.choice(junk), rng.choice(junk))
            self.assertFalse(result[0])
            self.assertIn(result[1], known)
            result = is_frozen(rng.choice(junk), rng.choice(junk))
            self.assertIn(result[1], (False, True) if result[0] else ("Invalid current minute", "Invalid freeze minute"))

    def test_random_invalid_submissions_are_rejected(self):
        rng = random.Random(1509)
        for _ in range(300):
            s = sub(rng.choice(TEAMS), rng.choice(PROBLEMS), rng.randint(0, 120), rng.choice(VERDICT_LIST))
            field = rng.choice(["team", "problem", "minute"])
            s[field] = rng.choice([None, 5, -1, 2.5, "", " ", [], True])
            if field == "minute" and s[field] == 5:
                continue
            self.assertEqual(build_scoreboard([s], 200), (False, "Invalid submission"))

    def test_random_invalid_verdicts_and_times(self):
        rng = random.Random(1510)
        for _ in range(200):
            self.assertEqual(build_scoreboard([sub(verdict=rng.choice(["ac", "OK", "", None, 5]))], 200), (False, "Invalid verdict"))
            self.assertEqual(build_scoreboard([], rng.choice([-1, "5", None, 1.5])), (False, "Invalid current minute"))
            self.assertEqual(build_scoreboard([], 5, rng.choice([-1, "5", 1.5])), (False, "Invalid freeze minute"))


if __name__ == "__main__":
    unittest.main()
