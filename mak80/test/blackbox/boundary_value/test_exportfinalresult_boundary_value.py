# Black-box testing, technique: boundary value analysis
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


class TestBoundaryValue(unittest.TestCase):
    def test_solved_zero_valid(self):
        self.assertIn("solved 0", ok([row(solved=0)], "F"))

    def test_solved_minus_one_invalid(self):
        self.assertEqual(export_results_report([row(solved=-1)], "F"), BAD)

    def test_solved_one_valid(self):
        self.assertIn("solved 1", ok([row(solved=1)], "F"))

    def test_solved_large(self):
        self.assertIn("solved 100000", ok([row(solved=100000)], "F"))

    def test_penalty_zero_valid(self):
        self.assertIn("penalty 0", ok([row(penalty=0)], "F"))

    def test_penalty_below_zero_invalid(self):
        self.assertEqual(export_results_report([row(penalty=-0.001)], "F"), BAD)

    def test_penalty_just_above_zero(self):
        self.assertIn("penalty 0.001", ok([row(penalty=0.001)], "F"))

    def test_penalty_large(self):
        self.assertIn("penalty 1000000", ok([row(penalty=1000000)], "F"))

    def test_zero_teams(self):
        self.assertIn("No teams", ok([], "F"))

    def test_one_team(self):
        self.assertIn("1. red", ok([row()], "F"))

    def test_two_teams(self):
        self.assertIn("2. ", ok([row("a", 2, 1), row("b", 1, 1)], "F"))

    def test_tie_on_solved_penalty_differs_by_one(self):
        data = json.loads(ok([row("a", 2, 10), row("b", 2, 11)], "F", "json"))
        self.assertEqual([r["rank"] for r in data["results"]], [1, 2])

    def test_tie_exact(self):
        data = json.loads(ok([row("a", 2, 10), row("b", 2, 10)], "F", "json"))
        self.assertEqual([r["rank"] for r in data["results"]], [1, 1])

    def test_solved_differs_by_one(self):
        data = json.loads(ok([row("a", 2, 99), row("b", 3, 999)], "F", "json"))
        self.assertEqual(data["results"][0]["team"], "b")

    def test_rank_after_tie_skips(self):
        data = json.loads(ok([row("a", 2, 1), row("b", 2, 1), row("c", 2, 1), row("d", 1, 1)], "F", "json"))
        self.assertEqual([r["rank"] for r in data["results"]], [1, 1, 1, 4])

    def test_name_one_character(self):
        self.assertIn("Final results: X", ok([row()], "X"))

    def test_name_only_space_invalid(self):
        self.assertEqual(export_results_report([row()], " "), (False, "Invalid contest name"))

    def test_team_one_character(self):
        self.assertIn("1. a ", ok([row("a")], "F"))

    def test_team_only_space_invalid(self):
        self.assertEqual(export_results_report([row(" ")], "F"), BAD)

    def test_format_empty_string_invalid(self):
        self.assertEqual(export_results_report([row()], "F", ""), (False, "Invalid format"))

    def test_format_csv_header_present(self):
        self.assertTrue(ok([], "F", "csv").startswith("rank,team"))


    def test_not_a_list_boundary(self):
        self.assertEqual(export_results_report(0, "F"), BAD)

    def test_row_type_boundary(self):
        self.assertEqual(export_results_report([0], "F"), BAD)

    def test_duplicate_boundary(self):
        self.assertEqual(export_results_report([row("a"), row("a")], "F"), (False, "Duplicate team"))

    def test_csv_with_one_row_boundary(self):
        self.assertEqual(ok([row("a", 1, 1)], "F", "csv").split("\n")[1], "1,a,1,1")


if __name__ == "__main__":
    unittest.main()
