"""BLACK-BOX TESTING - Category Partition for solutions, requirements and feedback.

Covers issues #35 - #43. Tool: Python unittest (run with coverage.py).
"""

import unittest

from judge import JudgeError, contests, ranking, submissions
from judge.analysis import estimate_growth, make_inputs, measure_scalability
from judge.feedback import build_feedback
from spg30.test.helper import FAST, NOW, make_contest, submit


class TestSubmitAndVerify(unittest.TestCase):          # 38, 39
    def setUp(self):
        self.state, self.cid, self.pid = make_contest()

    def test_correct_code_accepted(self):
        sub = submit(self, FAST)
        self.assertEqual((sub["verdict"], sub["passed"], sub["score"]), ("AC", 2, 100.0))

    def test_partly_correct_code_gets_part_of_the_points(self):
        sub = submit(self, "print(6)")
        self.assertEqual((sub["verdict"], sub["passed"], sub["score"]), ("WA", 1, 50.0))

    def test_crash(self):
        self.assertEqual(submit(self, "print(1/0)")["verdict"], "RE")

    def test_syntax_error(self):
        self.assertEqual(submit(self, "print(")["verdict"], "CE")

    def test_endless_loop(self):
        self.assertEqual(submissions.run_test_case("while True: pass", "", "1", 1), "TLE")

    def rejected(self, user="alice", problem=None, language="python", source="x", now=NOW):
        with self.assertRaises(JudgeError):
            submissions.submit_solution(self.state, user, self.cid, problem or self.pid,
                                        language, source, now)

    def test_unknown_user_rejected(self):
        self.rejected(user="nobody")

    def test_user_without_team_rejected(self):
        self.rejected(user="admin")

    def test_unknown_problem_rejected(self):
        self.rejected(problem="P99")

    def test_other_language_rejected(self):
        self.rejected(language="java")

    def test_empty_source_rejected(self):
        self.rejected(source="")

    def test_same_code_twice_rejected(self):
        submit(self, FAST)
        with self.assertRaises(JudgeError):
            submit(self, FAST, seconds=60)


class TestRequirements(unittest.TestCase):              # 40
    def setUp(self):
        self.state, self.cid, self.pid = make_contest()

    def test_saved_on_the_problem(self):
        contests.set_requirements(self.state, "admin", self.pid, "O(n)", None, "list")
        saved = self.state["problems"][self.pid]["requirements"]
        self.assertEqual((saved["max_time_class"], saved["max_space_class"]), ("O(n)", None))

    def test_contestant_not_allowed(self):
        with self.assertRaises(JudgeError):
            contests.set_requirements(self.state, "alice", self.pid, "O(n)")

    def test_unknown_class(self):
        with self.assertRaises(JudgeError):
            contests.set_requirements(self.state, "admin", self.pid, "fast")

    def test_unknown_input_kind(self):
        with self.assertRaises(JudgeError):
            contests.set_requirements(self.state, "admin", self.pid, input_kind="tree")


class TestGrowthClasses(unittest.TestCase):             # 35, 36
    SIZES = [100, 200, 400, 800, 1600]

    def test_constant(self):
        self.assertEqual(estimate_growth(self.SIZES, [5, 5, 5, 5, 5]), "O(1)")

    def test_linear(self):
        self.assertEqual(estimate_growth(self.SIZES, [n * 2 + 7 for n in self.SIZES]), "O(n)")

    def test_quadratic(self):
        self.assertEqual(estimate_growth(self.SIZES, [n * n for n in self.SIZES]), "O(n^2)")

    def test_cubic(self):
        self.assertEqual(estimate_growth(self.SIZES, [n ** 3 for n in self.SIZES]), "O(n^3)")

    def test_exponential(self):
        self.assertEqual(estimate_growth([4, 6, 8, 10], [16, 64, 256, 1024]), "O(2^n)")


class TestScalability(unittest.TestCase):               # 43, real runs
    def test_list_kept_in_memory_uses_linear_space(self):
        report = measure_scalability("n = int(input())\nx = list(range(n))\nprint(len(x))",
                                     make_inputs("number", [20000, 40000, 80000, 160000]), repeats=1)
        self.assertEqual((report["status"], report["space_class"]), ("OK", "O(n)"))

    def test_too_slow_stops_the_measurement(self):
        report = measure_scalability("while True: pass", make_inputs("number", [1, 2, 3, 4]), 1, 1)
        self.assertEqual((report["status"], report["runs"], report["time_class"]), ("TLE", [], None))

    def test_crash_stops_the_measurement(self):
        report = measure_scalability("print(1/0)", make_inputs("number", [1, 2, 3, 4]), 5, 1)
        self.assertEqual(report["status"], "RE")

    def test_exit_code_zero_is_fine(self):
        report = measure_scalability("raise SystemExit(0)", make_inputs("number", [1]), 5, 1)
        self.assertEqual((report["status"], report["largest_size"]), ("OK", 1))


class TestRankAndCompare(unittest.TestCase):            # 37, 42
    def test_wrong_solution_is_not_analysed(self):
        self.state, self.cid, self.pid = make_contest()
        contests.set_requirements(self.state, "admin", self.pid)
        sub = submit(self, "print(6)")
        with self.assertRaises(JudgeError):
            ranking.analyse_submission(self.state, "admin", sub["id"])

    def test_accepted_solution_is_analysed_and_ranked(self):
        self.state, self.cid, self.pid = make_contest()
        contests.set_requirements(self.state, "admin", self.pid, "O(n)", "O(n)")
        sub = submit(self, FAST)
        ranking.analyse_submission(self.state, "judge", sub["id"])
        rows = ranking.rank_solutions(self.state, self.pid)
        self.assertEqual([(r["rank"], r["id"], r["missed"]) for r in rows], [(1, sub["id"], "-")])

    def test_team_in_the_middle(self):
        rows = [{"team": t, "rank": r, "solved": s, "points": p}
                for t, r, s, p in (("A", 1, 2, 200), ("B", 2, 1, 150), ("C", 3, 0, 0))]
        self.assertEqual(ranking.compare_with_others(rows, "B"),
                         {"rank": 2, "teams": 3, "ahead": ["A"], "behind": ["C"],
                          "solved_gap": 1, "points_gap": 50})

    def test_team_not_on_the_board(self):
        with self.assertRaises(JudgeError):
            ranking.compare_with_others([], "A")


class TestFeedback(unittest.TestCase):                  # 41
    SAMPLE = {"input": "4", "output": "6", "sample": True}
    HIDDEN = {"input": "secret", "output": "hidden answer", "sample": False}

    def test_accepted(self):
        self.assertIn("all 2 tests", build_feedback("AC", 2, 2, ""))

    def test_syntax_error_names_the_line(self):
        self.assertIn("line 2", build_feedback("CE", 0, 2, "x = 1\ny = = 2"))

    def test_sample_failure_shows_the_data(self):
        self.assertIn("'6'", build_feedback("WA", 0, 2, "", 1, self.SAMPLE))

    def test_hidden_failure_does_not_show_the_data(self):
        text = build_feedback("WA", 1, 2, "", 2, self.HIDDEN)
        self.assertIn("test 2 (hidden)", text)
        self.assertNotIn("secret", text)
        self.assertNotIn("hidden answer", text)

    def test_time_limit_is_named(self):
        self.assertIn("2 s", build_feedback("TLE", 0, 2, "", 2, self.HIDDEN, 2))

    def test_unknown_verdict(self):
        with self.assertRaises(ValueError):
            build_feedback("??", 0, 1, "")


if __name__ == "__main__":
    unittest.main()
