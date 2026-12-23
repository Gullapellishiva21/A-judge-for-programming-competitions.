"""BLACK-BOX TESTING - Boundary Value Analysis for solutions and requirements.

Covers issues #35 - #43. Tool: Python unittest (run with coverage.py).
"""

import unittest
from datetime import timedelta

from judge import JudgeError, contests, submissions
from judge.analysis import estimate_growth
from spg30.test.helper import FAST, NOW, make_contest, submit


class TestRequirementSizes(unittest.TestCase):
    def setUp(self):
        self.state, self.cid, self.pid = make_contest()

    def save(self, sizes):
        return contests.set_requirements(self.state, "admin", self.pid, sizes=sizes)

    def refused(self, sizes):
        with self.assertRaises(JudgeError):
            self.save(sizes)

    def test_three_sizes_refused(self):
        self.refused([1, 2, 3])

    def test_four_sizes_allowed(self):
        self.assertEqual(self.save([1, 2, 3, 4])["sizes"], [1, 2, 3, 4])

    def test_ten_sizes_allowed(self):
        self.assertEqual(len(self.save(range(1, 11))["sizes"]), 10)

    def test_eleven_sizes_refused(self):
        self.refused(range(1, 12))

    def test_first_size_zero_refused(self):
        self.refused([0, 1, 2, 3])

    def test_largest_size_allowed(self):
        self.assertEqual(self.save([1, 2, 3, 1000000])["sizes"][-1], 1000000)

    def test_above_largest_size_refused(self):
        self.refused([1, 2, 3, 1000001])

    def test_equal_sizes_refused(self):
        self.refused([1, 2, 2, 3])


class TestGrowthLimits(unittest.TestCase):
    def test_three_measurements_refused(self):
        with self.assertRaises(ValueError):
            estimate_growth([1, 2, 3], [1, 2, 3])

    def test_change_of_exactly_twenty_percent_is_constant(self):
        self.assertEqual(estimate_growth([10, 20, 40, 80], [80, 85, 90, 100]), "O(1)")

    def test_change_just_above_twenty_percent_is_growth(self):
        self.assertNotEqual(estimate_growth([10, 20, 40, 80], [79, 85, 90, 100]), "O(1)")

    def test_change_equal_to_noise_is_constant(self):
        self.assertEqual(estimate_growth([10, 20, 40, 80], [0, 1, 2, 4], noise=4), "O(1)")

    def test_change_above_noise_is_growth(self):
        self.assertNotEqual(estimate_growth([10, 20, 40, 80], [0, 1, 2, 5], noise=4), "O(1)")


    def test_exponential_is_tried_up_to_size_1000(self):
        self.assertEqual(estimate_growth([997, 998, 999, 1000], [1, 2, 4, 8]), "O(2^n)")
        self.assertNotEqual(estimate_growth([998, 999, 1000, 1001], [1, 2, 4, 8]), "O(2^n)")


class TestSubmitLimits(unittest.TestCase):
    def setUp(self):
        self.state, self.cid, self.pid = make_contest()

    def check(self, source="x", now=NOW):
        return submissions.validate_submission(self.state, "alice", self.cid, self.pid,
                                               "python", source, now)

    def test_64_kb_allowed(self):
        self.assertEqual(self.check("x" * 65536), "Alpha")

    def test_one_byte_more_refused(self):
        with self.assertRaises(JudgeError):
            self.check("x" * 65537)

    def test_last_second_allowed(self):
        self.assertEqual(self.check(now=NOW + timedelta(minutes=175, seconds=-1)), "Alpha")

    def test_end_of_contest_refused(self):
        with self.assertRaises(JudgeError):
            self.check(now=NOW + timedelta(minutes=175))

    def test_resubmit_after_29_seconds_refused(self):
        submit(self, FAST)
        with self.assertRaises(JudgeError):
            submit(self, "print(6)", seconds=29)

    def test_resubmit_after_30_seconds_allowed(self):
        submit(self, FAST)
        self.assertEqual(submit(self, "print(6)", seconds=30)["verdict"], "WA")


if __name__ == "__main__":
    unittest.main()
