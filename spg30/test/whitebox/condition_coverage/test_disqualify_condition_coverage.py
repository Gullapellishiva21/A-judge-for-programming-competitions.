# White-box testing, technique: condition coverage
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


class TestConditionCoverage(unittest.TestCase):
    # isinstance(value, str) and value.strip() != ""
    def test_team_not_a_string(self):
        self.assertEqual(disqualify({}, SUBS, 5, "x", "admin"), (False, "Invalid team"))

    def test_team_only_spaces(self):
        self.assertEqual(disqualify({}, SUBS, "  ", "x", "admin"), (False, "Invalid team"))

    # not text or too long
    def test_reason_not_text(self):
        self.assertEqual(disqualify({}, SUBS, "A", 5, "admin"), (False, "Invalid reason"))

    def test_reason_text_but_too_long(self):
        self.assertEqual(disqualify({}, SUBS, "A", "x" * 201, "admin"), (False, "Invalid reason"))

    def test_reason_neither(self):
        self.assertTrue(disqualify({}, SUBS, "A", "x", "admin")[0])

    # isinstance(s, dict) and s.get("team") == team
    def test_entry_is_not_a_dict(self):
        self.assertEqual(disqualify({}, ["A"], "A", "x", "admin"), (False, "Team not found"))

    def test_entry_of_another_team(self):
        self.assertEqual(disqualify({}, [sub("B", 1)], "A", "x", "admin"), (False, "Team not found"))


if __name__ == "__main__":
    unittest.main()
