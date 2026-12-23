"""WHITE-BOX TESTING - Branch coverage for analysis.py, ranking.py and feedback.py.

Covers issues #35 - #43. Tool: Python unittest (run with coverage.py).
"""

import unittest

from judge import JudgeError
from judge.analysis import _fit_error, class_index, estimate_growth, make_inputs, measure_run
from judge.feedback import build_feedback
from judge.ranking import analyse_submission, missed_requirements, rank_solutions


def report(status="OK", time="O(n)", space="O(1)", runs=None):
    return {"status": status, "time_class": time, "space_class": space, "largest_size": 8,
            "runs": [{"seconds": 1.0}] if runs is None else runs}


class TestAnalysisBranches(unittest.TestCase):
    def test_B1_different_lengths(self):
        with self.assertRaises(ValueError):
            estimate_growth([1, 2, 3, 4], [1])

    def test_B3_sizes_not_increasing(self):
        with self.assertRaises(ValueError):
            estimate_growth([4, 3, 2, 1], [1, 2, 3, 4])

    def test_B4_negative_measurement(self):
        with self.assertRaises(ValueError):
            estimate_growth([1, 2, 3, 4], [-1, 2, 3, 4])

    def test_B5_all_zero_is_constant(self):
        self.assertEqual(estimate_growth([1, 2, 3, 4], [0, 0, 0, 0]), "O(1)")

    def test_fit_with_falling_values_uses_the_mean(self):
        self.assertAlmostEqual(_fit_error([1, 2, 3], [3, 2, 1], 1), 26 / 49)

    def test_fit_with_negative_start_goes_through_zero(self):
        self.assertAlmostEqual(_fit_error([1, 2], [0, 5], 1), 25 / 29)

    def test_one_noisy_large_input_does_not_change_the_class(self):
        self.assertEqual(estimate_growth([500, 1000, 2000, 4000],
                                         [0.0059, 0.0253, 0.1045, 0.5736], 0.002), "O(n^2)")

    def test_unknown_class_name(self):
        with self.assertRaises(JudgeError):
            class_index("O(?)")

    def test_unknown_input_kind(self):
        with self.assertRaises(JudgeError):
            make_inputs("graph", [1])

    def test_input_templates(self):
        self.assertEqual(make_inputs("{n} {n}", [5]), [(5, "5 5\n")])
        (_, text), = make_inputs("{word}", [6])
        self.assertRegex(text, "^[a-j]{6}\n$")

    def test_run_fails(self):
        self.assertEqual(measure_run("raise ValueError", "", 5, 1), ("RE", None, None))

    def test_run_without_repeats_still_checks_the_memory_run(self):
        self.assertEqual(measure_run("raise SystemExit(3)", "", 5, 0), ("RE", None, None))


class TestRankingBranches(unittest.TestCase):
    def test_no_limits(self):
        self.assertEqual(missed_requirements(report(), {}), [])

    def test_inside_and_outside_the_limits(self):
        rules = {"max_time_class": "O(log n)", "max_space_class": "O(1)"}
        self.assertEqual(missed_requirements(report(), rules), ["time is O(n), allowed O(log n)"])

    def test_n_log_n_is_accepted_where_n_is_allowed(self):
        rules = {"max_time_class": "O(n)"}
        self.assertEqual(missed_requirements(report(time="O(n log n)"), rules), [])
        self.assertEqual(len(missed_requirements(report(time="O(n^2)"), rules)), 1)

    def test_stopped_and_not_measured(self):
        missed = missed_requirements(report("TLE", None, None), {"max_time_class": "O(n)"})
        self.assertEqual(len(missed), 2)

    def test_analyse_errors(self):
        state = {"users": {"j": {"role": "judge"}, "c": {"role": "contestant"}},
                 "problems": {"P1": {}},
                 "submissions": {"S1": {"verdict": "AC", "problem_id": "P1"}}}
        for user, sid, text in (("x", "S1", "only judges"), ("c", "S1", "only judges"),
                                ("j", "S9", "unknown"), ("j", "S1", "requirements")):
            with self.assertRaisesRegex(JudgeError, text):
                analyse_submission(state, user, sid)

    def test_rank_skips_and_unknown_problem(self):
        base = {"id": "S1", "team": "A", "problem_id": "P1", "verdict": "AC"}
        state = {"problems": {"P1": {}, "P2": {}}, "submissions": {
            "S1": dict(base), "S2": dict(base, problem_id="P2"), "S3": dict(base, verdict="WA"),
            "S4": dict(base, id="S4", analysis=report("TLE", None, None, []))}}
        self.assertEqual([r["id"] for r in rank_solutions(state, "P1")], ["S4"])
        with self.assertRaises(JudgeError):
            rank_solutions(state, "P9")


class TestFeedbackBranches(unittest.TestCase):
    def test_compile_error_that_compiles_now(self):
        self.assertEqual(build_feedback("CE", 0, 1, "x = 1"), "The code could not be compiled.")

    def test_no_failed_test_given(self):
        self.assertNotIn("First failure", build_feedback("RE", 0, 1, ""))

    def test_time_limit_not_given(self):
        self.assertNotIn("time limit is", build_feedback("TLE", 0, 1, ""))


if __name__ == "__main__":
    unittest.main()
