# White-box testing, technique: symbolic execution and concolic testing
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


class TestSymbolicExecution(unittest.TestCase):
    def test_path_name_invalid(self):
        self.assertEqual(export_results_report([], ""), (False, "Invalid contest name"))

    def test_path_format_invalid(self):
        self.assertEqual(export_results_report([], "F", "xml"), (False, "Invalid format"))

    def test_path_standings_not_list(self):
        self.assertEqual(export_results_report(0, "F"), BAD)

    def test_path_row_not_dict(self):
        self.assertEqual(export_results_report(["x"], "F"), BAD)

    def test_path_team_invalid(self):
        self.assertEqual(export_results_report([row(team=0)], "F"), BAD)

    def test_path_solved_invalid(self):
        self.assertEqual(export_results_report([row(solved="a")], "F"), BAD)

    def test_path_penalty_invalid(self):
        self.assertEqual(export_results_report([row(penalty=-9)], "F"), BAD)

    def test_path_duplicate_team(self):
        self.assertEqual(export_results_report([row("a"), row("a")], "F"), (False, "Duplicate team"))

    def test_path_json_with_rows(self):
        self.assertEqual(json.loads(ok([row("a", 2, 5)], "F", "json"))["results"][0]["rank"], 1)

    def test_path_csv_with_rows(self):
        self.assertEqual(ok([row("a", 2, 5)], "F", "csv").split("\n")[1], "1,a,2,5")

    def test_path_text_empty(self):
        self.assertEqual(ok([], "F"), "Final results: F\nNo teams")

    def test_path_text_with_rows(self):
        self.assertEqual(ok([row("a", 2, 5)], "F").split("\n")[1], "1. a - solved 2, penalty 5")

    def test_path_tie_true(self):
        self.assertEqual([r["rank"] for r in _rank_rows([row("a", 3, 7), row("b", 3, 7)])], [1, 1])

    def test_path_tie_false_solved(self):
        self.assertEqual([r["rank"] for r in _rank_rows([row("a", 4, 7), row("b", 3, 7)])], [1, 2])

    def test_path_tie_false_penalty(self):
        self.assertEqual([r["rank"] for r in _rank_rows([row("a", 3, 7), row("b", 3, 8)])], [1, 2])

    def test_concolic_run_1(self):
        self.assertEqual(ok([row("a", 1, 10)], "F", "csv"), "rank,team,solved,penalty\n1,a,1,10")

    def test_concolic_run_2_add_second_team_same_values(self):
        self.assertEqual(ok([row("a", 1, 10), row("b", 1, 10)], "F", "csv"), "rank,team,solved,penalty\n1,a,1,10\n1,b,1,10")

    def test_concolic_run_3_negate_penalty_equality(self):
        self.assertEqual(ok([row("a", 1, 10), row("b", 1, 11)], "F", "csv"), "rank,team,solved,penalty\n1,a,1,10\n2,b,1,11")

    def test_concolic_run_4_negate_solved_equality(self):
        self.assertEqual(ok([row("a", 1, 10), row("b", 2, 10)], "F", "csv"), "rank,team,solved,penalty\n1,b,2,10\n2,a,1,10")


if __name__ == "__main__":
    unittest.main()
