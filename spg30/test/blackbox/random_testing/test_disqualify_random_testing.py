# Black-box testing, technique: random testing
# Tool: unittest (coverage.py for coverage). Functions under test: disqualify and recompute_rankings (spg30/disqualify.py)
# Each test states its input and expected result; run to see the actual result.

import random
import unittest
from spg30.disqualify import disqualify, recompute_rankings


def sub(team, minute, verdict="AC", problem="P1"):
    return {"team": team, "problem": problem, "minute": minute, "verdict": verdict}


SUBS = [sub("A", 10), sub("B", 20), sub("C", 30)]


def ranks(submissions, disqualified, minute=100, **options):
    ok, rows = recompute_rankings(submissions, disqualified, minute, **options)
    assert ok, rows
    return [(r["team"], r["rank"]) for r in rows]


class TestRandom(unittest.TestCase):
    def make(self, rng):
        return [sub(rng.choice("ABCDEFG"), rng.randint(0, 99), rng.choice(["AC", "WA", "CE", "TLE"]),
                    rng.choice(["P1", "P2", "P3"])) for _ in range(rng.randint(1, 40))]

    def test_same_ranks_as_a_contest_without_the_disqualified_teams(self):
        rng = random.Random(18)
        for _ in range(300):
            subs = self.make(rng)
            teams = sorted({s["team"] for s in subs})
            out = {t: "x" for t in teams if rng.random() < 0.3}
            active = [r for r in ranks(subs, out) if r[1] is not None]
            self.assertEqual(active, ranks([s for s in subs if s["team"] not in out], {}))

    def test_every_team_is_listed_exactly_once(self):
        rng = random.Random(19)
        for _ in range(300):
            subs = self.make(rng)
            teams = sorted({s["team"] for s in subs})
            out = {t: "x" for t in teams if rng.random() < 0.5}
            rows = ranks(subs, out)
            self.assertEqual(sorted(t for t, _ in rows), teams)
            self.assertEqual({t for t, rank in rows if rank is None}, set(out))

    def test_disqualifying_never_makes_another_rank_worse(self):
        rng = random.Random(20)
        for _ in range(300):
            subs = self.make(rng)
            team = rng.choice(subs)["team"]
            ok, out = disqualify({}, subs, team, "x", "admin")
            self.assertTrue(ok)
            before, after = dict(ranks(subs, {})), dict(ranks(subs, out))
            for name in before:
                if name != team:
                    self.assertLessEqual(after[name], before[name])


if __name__ == "__main__":
    unittest.main()
