# White-box testing, technique: symbolic execution and concolic testing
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


class TestSymbolicExecution(unittest.TestCase):
    def test_D1_to_D8(self):
        cases = [("P", {}, SUBS, "A", "x", "Only an admin can disqualify"),
                 ("admin", None, SUBS, "A", "x", "Invalid disqualified list"),
                 ("admin", {}, None, "A", "x", "Invalid submissions"),
                 ("admin", {}, SUBS, "", "x", "Invalid team"),
                 ("admin", {}, SUBS, "A", "", "Invalid reason"),
                 ("admin", {"A": "x"}, SUBS, "A", "x", "Already disqualified"),
                 ("admin", {}, [], "A", "x", "Team not found"),
                 ("admin", {}, SUBS, "A", "x", {"A": "x"})]
        for number, (role, out, subs, team, reason, expected) in enumerate(cases, start=1):
            with self.subTest("D%d" % number):
                self.assertEqual(disqualify(out, subs, team, reason, role), (number == 8, expected))

    def test_R1_invalid_disqualified(self):
        self.assertEqual(recompute_rankings([], None, 0), (False, "Invalid disqualified list"))

    def test_R2_scoreboard_error(self):
        self.assertEqual(recompute_rankings(None, {}, 0), (False, "Invalid submissions"))

    def test_R3_no_rows(self):
        self.assertEqual(ranks([], {}), [])

    def test_R4_row_disqualified(self):
        self.assertEqual(ranks([sub("A", 1)], {"A": "x"}), [("A", None)])

    def test_R5_new_key(self):
        self.assertEqual(ranks([sub("A", 1)], {}), [("A", 1)])

    def test_R6_same_key(self):
        self.assertEqual(ranks([sub("A", 1), sub("B", 1)], {}), [("A", 1), ("B", 1)])


if __name__ == "__main__":
    unittest.main()
