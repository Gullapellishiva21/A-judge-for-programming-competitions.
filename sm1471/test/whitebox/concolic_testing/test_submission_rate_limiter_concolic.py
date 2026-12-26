
import unittest
from unittest.mock import patch

import sm1471.submission_rate_limiter as srl


class TestSubmissionRateLimiterConcolic(unittest.TestCase):
    def at(self, limiter, user, now):
        with patch.object(srl.time, "monotonic", return_value=now):
            return limiter.allow_submission(user)

    def test_run1(self):
        limiter = srl.SubmissionRateLimiter(2, 60)
        self.assertTrue(self.at(limiter, "u", 0))

    def test_run2(self):
        limiter = srl.SubmissionRateLimiter(2, 60)
        self.at(limiter, "u", 0)
        self.assertTrue(self.at(limiter, "u", 10))

    def test_run3(self):
        limiter = srl.SubmissionRateLimiter(2, 60)
        self.at(limiter, "u", 0)
        self.at(limiter, "u", 10)
        self.assertFalse(self.at(limiter, "u", 20))

    def test_run4(self):
        limiter = srl.SubmissionRateLimiter(2, 60)
        self.at(limiter, "u", 0)
        self.at(limiter, "u", 10)
        self.assertTrue(self.at(limiter, "u", 60))
        self.assertEqual(list(limiter.submissions["u"]), [10, 60])

    def test_run5(self):
        limiter = srl.SubmissionRateLimiter(2, 60)
        self.at(limiter, "u", 0)
        self.at(limiter, "u", 10)
        self.assertTrue(self.at(limiter, "u", 200))
        self.assertEqual(list(limiter.submissions["u"]), [200])

    def test_run6(self):
        limiter = srl.SubmissionRateLimiter(0, 60)
        self.assertFalse(self.at(limiter, "u", 0))

    def test_run7(self):
        limiter = srl.SubmissionRateLimiter(1, 60)
        self.at(limiter, "a", 0)
        self.assertFalse(self.at(limiter, "a", 1))
        self.assertTrue(self.at(limiter, "b", 2))

    def test_run8(self):
        limiter = srl.SubmissionRateLimiter()
        self.assertEqual((limiter.max_submissions, limiter.time_window), (5, 60))

    def test_run9(self):
        limiter = srl.SubmissionRateLimiter(3, 30)
        self.assertEqual((limiter.max_submissions, limiter.time_window), (3, 30))

    def test_run10(self):
        limiter = srl.SubmissionRateLimiter(1, 60)
        self.at(limiter, "u", 0)
        self.assertFalse(self.at(limiter, "u", 59.9))
        self.assertTrue(self.at(limiter, "u", 60))