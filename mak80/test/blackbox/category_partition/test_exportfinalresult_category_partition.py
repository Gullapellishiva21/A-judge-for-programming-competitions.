# Black-box testing, technique: category partition
# Tool: unittest (coverage.py for coverage). Function under test: export_results_report in exportfinalresult.py
# Each test states its input and expected result; run to see the actual result.

import json
import unittest
from mak80.exportfinalresult import export_results_report, _rank_rows, _is_number


def row(team="red", solved=3, penalty=120):
    return {"team": team, "solved": solved, "penalty": penalty}


def ok(*args, **kwargs):
    result = export_results_report(*args, **kwargs)
    assert result[0] is True, result
    return result[1]


BAD = (False, "Invalid standings")


class TestCategoryPartition(unittest.TestCase):
    def test_standings_none(self):
        self.assertEqual(export_results_report(None, "Final"), BAD)

    def test_standings_string(self):
        self.assertEqual(export_results_report("abc", "Final"), BAD)

    def test_standings_dict(self):
        self.assertEqual(export_results_report({"team": "a"}, "Final"), BAD)

    def test_standings_tuple(self):
        self.assertEqual(export_results_report((row(),), "Final"), BAD)

    def test_contest_name_none(self):
        self.assertEqual(export_results_report([row()], None), (False, "Invalid contest name"))

    def test_contest_name_number(self):
        self.assertEqual(export_results_report([row()], 5), (False, "Invalid contest name"))

    def test_contest_name_blank(self):
        self.assertEqual(export_results_report([row()], "   "), (False, "Invalid contest name"))

    def test_format_unknown(self):
        self.assertEqual(export_results_report([row()], "Final", "pdf"), (False, "Invalid format"))

    def test_format_uppercase_rejected(self):
        self.assertEqual(export_results_report([row()], "Final", "TEXT"), (False, "Invalid format"))

    def test_format_none_rejected(self):
        self.assertEqual(export_results_report([row()], "Final", None), (False, "Invalid format"))

    def test_row_not_dict(self):
        self.assertEqual(export_results_report(["red"], "Final"), BAD)

    def test_row_missing_team(self):
        self.assertEqual(export_results_report([{"solved": 1, "penalty": 1}], "Final"), BAD)

    def test_row_missing_solved(self):
        self.assertEqual(export_results_report([{"team": "a", "penalty": 1}], "Final"), BAD)

    def test_row_missing_penalty(self):
        self.assertEqual(export_results_report([{"team": "a", "solved": 1}], "Final"), BAD)

    def test_team_not_string(self):
        self.assertEqual(export_results_report([row(team=3)], "Final"), BAD)

    def test_team_blank(self):
        self.assertEqual(export_results_report([row(team=" ")], "Final"), BAD)

    def test_solved_string(self):
        self.assertEqual(export_results_report([row(solved="3")], "Final"), BAD)

    def test_solved_float(self):
        self.assertEqual(export_results_report([row(solved=2.5)], "Final"), BAD)

    def test_solved_negative(self):
        self.assertEqual(export_results_report([row(solved=-1)], "Final"), BAD)

    def test_solved_boolean(self):
        self.assertEqual(export_results_report([row(solved=True)], "Final"), BAD)

    def test_penalty_string(self):
        self.assertEqual(export_results_report([row(penalty="5")], "Final"), BAD)

    def test_penalty_negative(self):
        self.assertEqual(export_results_report([row(penalty=-5)], "Final"), BAD)

    def test_penalty_boolean(self):
        self.assertEqual(export_results_report([row(penalty=False)], "Final"), BAD)

    def test_duplicate_team(self):
        self.assertEqual(export_results_report([row("red"), row("red", 1, 1)], "Final"), (False, "Duplicate team"))

    def test_duplicate_team_other_case(self):
        self.assertEqual(export_results_report([row("red"), row(" RED ", 1, 1)], "Final"), (False, "Duplicate team"))

    def test_text_report(self):
        self.assertEqual(ok([row("gold", 4, 300), row("red", 3, 120)], "Final"),
                         "Final results: Final\n1. gold - solved 4, penalty 300\n2. red - solved 3, penalty 120")

    def test_csv_report(self):
        self.assertEqual(ok([row("gold", 4, 300), row("red", 3, 120)], "Final", "csv"),
                         "rank,team,solved,penalty\n1,gold,4,300\n2,red,3,120")

    def test_json_report(self):
        data = json.loads(ok([row("gold", 4, 300)], "Final", "json"))
        self.assertEqual(data, {"contest": "Final", "results": [{"rank": 1, "team": "gold", "solved": 4, "penalty": 300}]})

    def test_empty_standings_text(self):
        self.assertEqual(ok([], "Final"), "Final results: Final\nNo teams")

    def test_empty_standings_csv(self):
        self.assertEqual(ok([], "Final", "csv"), "rank,team,solved,penalty")

    def test_empty_standings_json(self):
        self.assertEqual(json.loads(ok([], "Final", "json")), {"contest": "Final", "results": []})

    def test_tied_teams_share_rank(self):
        data = json.loads(ok([row("b", 3, 100), row("a", 3, 100), row("c", 1, 5)], "F", "json"))
        self.assertEqual([r["rank"] for r in data["results"]], [1, 1, 3])

    def test_input_not_changed(self):
        standings = [row("b", 1, 9), row("a", 2, 3)]
        copy = [dict(r) for r in standings]
        ok(standings, "F")
        self.assertEqual(standings, copy)

    def test_contest_name_is_trimmed(self):
        self.assertTrue(ok([row()], "  Final  ").startswith("Final results: Final\n"))


if __name__ == "__main__":
    unittest.main()
