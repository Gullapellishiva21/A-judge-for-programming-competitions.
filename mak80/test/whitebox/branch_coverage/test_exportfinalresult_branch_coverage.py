# White-box testing, technique: branch coverage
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


class TestBranchCoverage(unittest.TestCase):
    def test_name_check_true(self):
        self.assertEqual(export_results_report([], None), (False, "Invalid contest name"))

    def test_name_check_false(self):
        self.assertTrue(export_results_report([], "F")[0])

    def test_format_check_true(self):
        self.assertEqual(export_results_report([], "F", "x"), (False, "Invalid format"))

    def test_format_check_false(self):
        self.assertTrue(export_results_report([], "F", "csv")[0])

    def test_list_check_true(self):
        self.assertEqual(export_results_report("x", "F"), BAD)

    def test_list_check_false(self):
        self.assertTrue(export_results_report([row()], "F")[0])

    def test_loop_zero_iterations(self):
        self.assertTrue(export_results_report([], "F")[0])

    def test_loop_many_iterations(self):
        self.assertTrue(export_results_report([row("a"), row("b")], "F")[0])

    def test_row_dict_check_true(self):
        self.assertEqual(export_results_report([None], "F"), BAD)

    def test_row_keys_check_true(self):
        self.assertEqual(export_results_report([{"team": "a"}], "F"), BAD)

    def test_team_check_true(self):
        self.assertEqual(export_results_report([row(team=1)], "F"), BAD)

    def test_solved_check_true(self):
        self.assertEqual(export_results_report([row(solved=None)], "F"), BAD)

    def test_penalty_check_true(self):
        self.assertEqual(export_results_report([row(penalty=None)], "F"), BAD)

    def test_all_row_checks_false(self):
        self.assertTrue(export_results_report([row()], "F")[0])

    def test_duplicate_branch_true(self):
        self.assertEqual(export_results_report([row("a"), row("A")], "F"), (False, "Duplicate team"))

    def test_duplicate_branch_false(self):
        self.assertTrue(export_results_report([row("a"), row("b")], "F")[0])

    def test_rank_tie_branch_true(self):
        self.assertEqual([r["rank"] for r in _rank_rows([row("a", 1, 1), row("b", 1, 1)])], [1, 1])

    def test_rank_tie_branch_false(self):
        self.assertEqual([r["rank"] for r in _rank_rows([row("a", 2, 1), row("b", 1, 1)])], [1, 2])

    def test_json_branch(self):
        self.assertIn('"contest"', ok([], "F", "json"))

    def test_csv_branch(self):
        self.assertTrue(ok([], "F", "csv").startswith("rank"))

    def test_text_branch(self):
        self.assertTrue(ok([], "F", "text").startswith("Final results"))

    def test_no_rows_branch_true(self):
        self.assertIn("No teams", ok([], "F"))

    def test_no_rows_branch_false(self):
        self.assertNotIn("No teams", ok([row()], "F"))


    def test_csv_with_rows_branch(self):
        self.assertEqual(ok([row("a", 1, 1)], "F", "csv").split("\n")[1], "1,a,1,1")


if __name__ == "__main__":
    unittest.main()
