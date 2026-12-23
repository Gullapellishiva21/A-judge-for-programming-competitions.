# White-box testing, technique: branch coverage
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


class TestBranchCoverage(unittest.TestCase):
    def test_role_check(self):
        self.assertTrue(disqualify({}, SUBS, "A", "x", "admin")[0])
        self.assertFalse(disqualify({}, SUBS, "A", "x", None)[0])

    def test_loop_with_no_rows(self):
        self.assertEqual(ranks([], {"A": "x"}), [])

    def test_row_disqualified_and_not(self):
        self.assertEqual(ranks(SUBS[:2], {"A": "x"}), [("B", 1), ("A", None)])

    def test_key_changed_and_not_changed(self):
        self.assertEqual(ranks([sub("A", 5), sub("B", 5), sub("C", 6)], {}), [("A", 1), ("B", 1), ("C", 3)])

    def test_scoreboard_error_is_passed_on(self):
        self.assertEqual(recompute_rankings([sub("A", 5, "??")], {}, 9), (False, "Invalid verdict"))


if __name__ == "__main__":
    unittest.main()
