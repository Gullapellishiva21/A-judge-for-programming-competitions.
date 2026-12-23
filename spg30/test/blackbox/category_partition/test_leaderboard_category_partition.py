"""BLACK-BOX TESTING - Category Partition (Member D, story D5).

Technique: for every function we split each input into CATEGORIES, list the
CHOICES of each category from the user-story specification only (not the
code), mark error choices [error] / single choices [single], and build one
TEST FRAME per meaningful combination. Each test method name is the frame.

Tool: Python unittest (run with coverage.py).
"""

import unittest

from judge.scoring import rank_leaderboard


# ---------------------------------------------------------------------------
# D5 rank_leaderboard(entries)
#   Category size      : empty | one team | many teams
#   Category ordering  : different solved | same solved, different penalty | full tie
#   Category validity  : valid | missing key [error] | negative value [error]
# ---------------------------------------------------------------------------
class TestRankLeaderboardCP(unittest.TestCase):
    def test_frame1_empty(self):
        self.assertEqual(rank_leaderboard([]), [])

    def test_frame2_single_team(self):
        result = rank_leaderboard([{"team": "A", "solved": 0, "penalty": 0}])
        self.assertEqual(result[0]["rank"], 1)

    def test_frame3_sorted_by_solved(self):
        result = rank_leaderboard([{"team": "A", "solved": 1, "penalty": 10},
                                   {"team": "B", "solved": 3, "penalty": 90}])
        self.assertEqual([r["team"] for r in result], ["B", "A"])

    def test_frame4_same_solved_lower_penalty_wins(self):
        result = rank_leaderboard([{"team": "A", "solved": 2, "penalty": 80},
                                   {"team": "B", "solved": 2, "penalty": 40}])
        self.assertEqual([(r["team"], r["rank"]) for r in result], [("B", 1), ("A", 2)])

    def test_frame5_full_tie_shares_rank(self):
        result = rank_leaderboard([{"team": "Zed", "solved": 2, "penalty": 50},
                                   {"team": "Amy", "solved": 2, "penalty": 50},
                                   {"team": "Bob", "solved": 1, "penalty": 5}])
        self.assertEqual([(r["team"], r["rank"]) for r in result],
                         [("Amy", 1), ("Zed", 1), ("Bob", 3)])

    def test_frame6_input_not_modified(self):
        entries = [{"team": "A", "solved": 1, "penalty": 1}]
        rank_leaderboard(entries)
        self.assertNotIn("rank", entries[0])

    def test_frame7_missing_key_error(self):
        with self.assertRaises(ValueError):
            rank_leaderboard([{"team": "A", "solved": 1}])

    def test_frame8_negative_value_error(self):
        with self.assertRaises(ValueError):
            rank_leaderboard([{"team": "A", "solved": -1, "penalty": 0}])


if __name__ == "__main__":
    unittest.main()
