"""WHITE-BOX TESTING - Condition coverage: each part of an and/or decides on its own.

Covers issues #35 - #43. Tool: Python unittest (run with coverage.py).
"""

import unittest

from judge.analysis import estimate_growth
from judge.feedback import build_feedback
from judge.submissions import check_rate_limit, compare_output, detect_duplicate, code_fingerprint
from spg30.test.helper import NOW


class TestConditions(unittest.TestCase):
    # sizes[0] < 1  or  not increasing
    def test_first_size_too_small_only(self):
        with self.assertRaises(ValueError):
            estimate_growth([0, 1, 2, 3], [1, 2, 3, 4])

    def test_not_increasing_only(self):
        with self.assertRaises(ValueError):
            estimate_growth([1, 2, 2, 3], [1, 2, 3, 4])

    # change <= noise  or  change <= 20 %
    def test_noise_part_only(self):
        self.assertEqual(estimate_growth([1, 2, 4, 8], [1, 2, 4, 8], noise=7), "O(1)")

    def test_ratio_part_only(self):
        self.assertEqual(estimate_growth([1, 2, 4, 8], [99, 99, 99, 100]), "O(1)")

    def test_neither_part(self):
        self.assertEqual(estimate_growth([8, 16, 32, 64], [8, 16, 32, 64]), "O(n)")

    # verdict == TLE  and  time_limit is not None
    def test_time_limit_line_needs_both(self):
        self.assertIn("limit is 3 s", build_feedback("TLE", 0, 1, "", time_limit=3))
        self.assertNotIn("limit is", build_feedback("TLE", 0, 1, ""))
        self.assertNotIn("limit is", build_feedback("WA", 0, 1, "", time_limit=3))

    # same team  and  same problem  (and same code)
    def test_same_team_and_same_problem(self):
        state = {"submissions": {"S1": {"team": "A", "problem_id": "P1", "code_hash":
                 code_fingerprint("x"), "time": NOW.strftime("%Y-%m-%d %H:%M:%S")}}}
        self.assertEqual([check_rate_limit(state, t, p, NOW) for t, p in
                          (("A", "P1"), ("B", "P1"), ("A", "P2"))], [30, 0, 0])
        self.assertEqual([detect_duplicate(state, t, p, s) for t, p, s in
                          (("A", "P1", "x"), ("B", "P1", "x"), ("A", "P2", "x"), ("A", "P1", "y"))],
                         [True, False, False, False])

    def test_float_comparison(self):
        self.assertTrue(compare_output("0.30000001 ok", "0.3 ok", "float"))
        self.assertFalse(compare_output("0.31", "0.3", "float"))
        self.assertFalse(compare_output("no", "ok", "float"))
        self.assertFalse(compare_output("1 2", "1", "float"))


if __name__ == "__main__":
    unittest.main()
