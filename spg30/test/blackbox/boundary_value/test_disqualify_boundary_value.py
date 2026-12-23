# Black-box testing, technique: boundary value analysis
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


class TestBoundaryValue(unittest.TestCase):
    def test_reason_of_1_character(self):
        self.assertTrue(disqualify({}, SUBS, "A", "x", "admin")[0])

    def test_empty_reason(self):
        self.assertFalse(disqualify({}, SUBS, "A", "", "admin")[0])

    def test_reason_of_200_characters(self):
        self.assertTrue(disqualify({}, SUBS, "A", "x" * 200, "admin")[0])

    def test_reason_of_201_characters(self):
        self.assertEqual(disqualify({}, SUBS, "A", "x" * 201, "admin"), (False, "Invalid reason"))

    def test_spaces_around_200_characters_do_not_count(self):
        self.assertTrue(disqualify({}, SUBS, "A", " " + "x" * 200 + " ", "admin")[0])

    def test_no_submissions(self):
        self.assertEqual(recompute_rankings([], {}, 0), (True, []))

    def test_only_team_disqualified(self):
        self.assertEqual(ranks([sub("A", 1)], {"A": "x"}), [("A", None)])

    def test_penalty_equal_shares_rank(self):
        self.assertEqual(ranks([sub("A", 10), sub("B", 10), sub("C", 11)], {}), [("A", 1), ("B", 1), ("C", 3)])

    def test_penalty_one_apart(self):
        self.assertEqual(ranks([sub("A", 10), sub("B", 11)], {}), [("A", 1), ("B", 2)])

    def test_tie_with_disqualified_team_is_removed(self):
        self.assertEqual(ranks([sub("A", 10), sub("B", 10), sub("C", 11)], {"A": "x"}), [("B", 1), ("C", 2), ("A", None)])


if __name__ == "__main__":
    unittest.main()
