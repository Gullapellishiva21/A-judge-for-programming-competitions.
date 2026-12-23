# White-box testing, technique: statement coverage
# Tool: unittest (coverage.py for coverage). Functions under test: disqualify and recompute_rankings (spg30/disqualify.py)
# Each test states its input and expected result; run to see the actual result.

import unittest
from spg30.disqualify import disqualify, recompute_rankings


def sub(team, minute, verdict="AC", problem="P1"):
    return {"team": team, "problem": problem, "minute": minute, "verdict": verdict}


SUBS = [sub("A", 10), sub("B", 20), sub("C", 30)]


def ranks(submissions, disqualified, minute=100, **options):
    ok, rows = recompute_rankings(submissions, disqualified, minute, **options)
    assert ok, rows
    return [(r["team"], r["rank"]) for r in rows]


class TestStatementCoverage(unittest.TestCase):
    def test_every_return_of_disqualify(self):
        for args, message in (
                (({}, SUBS, "A", "x", "participant"), "Only an admin can disqualify"),
                (([], SUBS, "A", "x", "admin"), "Invalid disqualified list"),
                (({}, None, "A", "x", "admin"), "Invalid submissions"),
                (({}, SUBS, None, "x", "admin"), "Invalid team"),
                (({}, SUBS, "A", None, "admin"), "Invalid reason"),
                (({"A": "x"}, SUBS, "A", "x", "admin"), "Already disqualified"),
                (({}, SUBS, "Z", "x", "admin"), "Team not found")):
            with self.subTest(message):
                self.assertEqual(disqualify(*args), (False, message))
        self.assertEqual(disqualify({}, SUBS, "A", "x", "admin"), (True, {"A": "x"}))

    def test_every_statement_of_recompute(self):
        self.assertEqual(recompute_rankings(SUBS, None, 1), (False, "Invalid disqualified list"))
        self.assertEqual(recompute_rankings(SUBS, {}, -1), (False, "Invalid current minute"))
        self.assertEqual(ranks(SUBS, {"B": "x"}), [("A", 1), ("C", 2), ("B", None)])


if __name__ == "__main__":
    unittest.main()
