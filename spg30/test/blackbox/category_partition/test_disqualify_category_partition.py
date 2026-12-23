# Black-box testing, technique: category partition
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


class TestDisqualify(unittest.TestCase):
    def test_admin_disqualifies_team(self):
        self.assertEqual(disqualify({}, SUBS, "A", " copied code ", "admin"), (True, {"A": "copied code"}))

    def test_second_team_is_added(self):
        self.assertEqual(disqualify({"A": "x"}, SUBS, "B", "y", "admin"), (True, {"A": "x", "B": "y"}))

    def test_input_is_not_changed(self):
        before = {"A": "x"}
        disqualify(before, SUBS, "B", "y", "admin")
        self.assertEqual(before, {"A": "x"})

    def test_participant_not_allowed(self):
        self.assertEqual(disqualify({}, SUBS, "A", "x", "participant"), (False, "Only an admin can disqualify"))

    def test_already_disqualified(self):
        self.assertEqual(disqualify({"A": "x"}, SUBS, "A", "y", "admin"), (False, "Already disqualified"))

    def test_unknown_team(self):
        self.assertEqual(disqualify({}, SUBS, "Z", "x", "admin"), (False, "Team not found"))

    def test_blank_team(self):
        self.assertEqual(disqualify({}, SUBS, " ", "x", "admin"), (False, "Invalid team"))

    def test_blank_reason(self):
        self.assertEqual(disqualify({}, SUBS, "A", " ", "admin"), (False, "Invalid reason"))


class TestRecompute(unittest.TestCase):
    def test_nobody_disqualified(self):
        self.assertEqual(ranks(SUBS, {}), [("A", 1), ("B", 2), ("C", 3)])

    def test_first_team_out_moves_the_others_up(self):
        self.assertEqual(ranks(SUBS, {"A": "x"}), [("B", 1), ("C", 2), ("A", None)])

    def test_middle_team_out(self):
        self.assertEqual(ranks(SUBS, {"B": "x"}), [("A", 1), ("C", 2), ("B", None)])

    def test_last_team_out_changes_no_rank(self):
        self.assertEqual(ranks(SUBS, {"C": "x"}), [("A", 1), ("B", 2), ("C", None)])

    def test_all_teams_out(self):
        self.assertEqual(ranks(SUBS, {"A": "x", "B": "x", "C": "x"}), [("A", None), ("B", None), ("C", None)])

    def test_status_is_shown(self):
        _, rows = recompute_rankings(SUBS, {"A": "x"}, 100)
        self.assertEqual([r["status"] for r in rows], ["active", "active", "disqualified"])

    def test_frozen_result_stays_hidden_from_participants(self):
        _, rows = recompute_rankings(SUBS, {"A": "x"}, 100, 25)
        self.assertEqual([(r["team"], r["solved"]) for r in rows], [("B", 1), ("C", 0), ("A", 1)])

    def test_admin_sees_frozen_result(self):
        _, rows = recompute_rankings(SUBS, {"A": "x"}, 100, 25, "admin")
        self.assertEqual([(r["team"], r["solved"]) for r in rows], [("B", 1), ("C", 1), ("A", 1)])

    def test_invalid_submissions(self):
        self.assertEqual(recompute_rankings("x", {}, 100), (False, "Invalid submissions"))


if __name__ == "__main__":
    unittest.main()
