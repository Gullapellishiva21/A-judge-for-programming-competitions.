# White-box testing, technique: condition coverage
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


class TestConditionCoverage(unittest.TestCase):
    def test_name_not_string(self):
        self.assertEqual(export_results_report([], 5), (False, "Invalid contest name"))

    def test_name_string_blank(self):
        self.assertEqual(export_results_report([], " "), (False, "Invalid contest name"))

    def test_name_both_false(self):
        self.assertTrue(export_results_report([], "F")[0])

    def test_row_not_dict(self):
        self.assertEqual(export_results_report([5], "F"), BAD)

    def test_row_dict_missing_key(self):
        self.assertEqual(export_results_report([{"team": "a", "solved": 1}], "F"), BAD)

    def test_row_dict_all_keys(self):
        self.assertTrue(export_results_report([row()], "F")[0])

    def test_team_not_string(self):
        self.assertEqual(export_results_report([row(team=[])], "F"), BAD)

    def test_team_string_blank(self):
        self.assertEqual(export_results_report([row(team="  ")], "F"), BAD)

    def test_team_both_false(self):
        self.assertTrue(export_results_report([row(team="x")], "F")[0])

    def test_solved_bool_true(self):
        self.assertEqual(export_results_report([row(solved=True)], "F"), BAD)

    def test_solved_not_int_with_non_bool(self):
        self.assertEqual(export_results_report([row(solved=1.0)], "F"), BAD)

    def test_solved_int_negative(self):
        self.assertEqual(export_results_report([row(solved=-1)], "F"), BAD)

    def test_solved_all_false(self):
        self.assertTrue(export_results_report([row(solved=0)], "F")[0])

    def test_penalty_not_number(self):
        self.assertEqual(export_results_report([row(penalty="1")], "F"), BAD)

    def test_penalty_number_negative(self):
        self.assertEqual(export_results_report([row(penalty=-1)], "F"), BAD)

    def test_penalty_all_false(self):
        self.assertTrue(export_results_report([row(penalty=0)], "F")[0])

    def test_tie_index_zero(self):
        self.assertEqual(_rank_rows([row("a", 1, 1)])[0]["rank"], 1)

    def test_tie_solved_differs(self):
        self.assertEqual([r["rank"] for r in _rank_rows([row("a", 2, 1), row("b", 1, 1)])], [1, 2])

    def test_tie_solved_same_penalty_differs(self):
        self.assertEqual([r["rank"] for r in _rank_rows([row("a", 1, 1), row("b", 1, 2)])], [1, 2])

    def test_tie_both_same(self):
        self.assertEqual([r["rank"] for r in _rank_rows([row("a", 1, 1), row("b", 1, 1)])], [1, 1])

    def test_is_number_int_true(self):
        self.assertTrue(_is_number(1))

    def test_is_number_float_true(self):
        self.assertTrue(_is_number(1.5))

    def test_is_number_type_false(self):
        self.assertFalse(_is_number(None))

    def test_is_number_bool_false(self):
        self.assertFalse(_is_number(False))

    def test_format_in_formats(self):
        for value in ("text", "csv", "json"):
            self.assertTrue(export_results_report([], "F", value)[0])

    def test_format_not_in_formats(self):
        self.assertEqual(export_results_report([], "F", "html"), (False, "Invalid format"))


    def test_standings_not_list(self):
        self.assertEqual(export_results_report(7, "F"), BAD)

    def test_duplicate_true(self):
        self.assertEqual(export_results_report([row("a"), row("a")], "F"), (False, "Duplicate team"))

    def test_csv_row_line(self):
        self.assertEqual(ok([row("a", 1, 1)], "F", "csv").split("\n")[1], "1,a,1,1")


if __name__ == "__main__":
    unittest.main()
