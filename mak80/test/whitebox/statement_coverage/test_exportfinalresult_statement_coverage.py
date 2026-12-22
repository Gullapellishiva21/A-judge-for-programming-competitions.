# White-box testing, technique: statement coverage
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


class TestStatementCoverage(unittest.TestCase):
    def test_is_number_int(self):
        self.assertTrue(_is_number(4))

    def test_is_number_float(self):
        self.assertTrue(_is_number(1.5))

    def test_is_number_bool(self):
        self.assertFalse(_is_number(True))

    def test_is_number_string(self):
        self.assertFalse(_is_number("1"))

    def test_bad_contest_name(self):
        self.assertEqual(export_results_report([], 1), (False, "Invalid contest name"))

    def test_bad_format(self):
        self.assertEqual(export_results_report([], "F", "x"), (False, "Invalid format"))

    def test_bad_standings_type(self):
        self.assertEqual(export_results_report(1, "F"), BAD)

    def test_bad_row_type(self):
        self.assertEqual(export_results_report([1], "F"), BAD)

    def test_bad_team(self):
        self.assertEqual(export_results_report([row(team="")], "F"), BAD)

    def test_bad_solved(self):
        self.assertEqual(export_results_report([row(solved=-2)], "F"), BAD)

    def test_bad_penalty(self):
        self.assertEqual(export_results_report([row(penalty=-2)], "F"), BAD)

    def test_duplicate(self):
        self.assertEqual(export_results_report([row("a"), row("a")], "F"), (False, "Duplicate team"))

    def test_rank_rows_tie_and_no_tie(self):
        rows = _rank_rows([row("a", 3, 10), row("b", 3, 10), row("c", 1, 5)])
        self.assertEqual([r["rank"] for r in rows], [1, 1, 3])

    def test_json_output(self):
        self.assertEqual(json.loads(ok([row("a", 1, 1)], "F", "json"))["contest"], "F")

    def test_csv_output(self):
        self.assertEqual(ok([row("a", 1, 1)], "F", "csv"), "rank,team,solved,penalty\n1,a,1,1")

    def test_text_output_empty(self):
        self.assertEqual(ok([], "F"), "Final results: F\nNo teams")

    def test_text_output_with_rows(self):
        self.assertEqual(ok([row("a", 1, 1)], "F"), "Final results: F\n1. a - solved 1, penalty 1")


if __name__ == "__main__":
    unittest.main()
