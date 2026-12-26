
import unittest
from datetime import datetime as D

from mak80.contest import create_contest

NOW = D(2027, 1, 1, 9)
S = D(2027, 1, 2, 10)
E = D(2027, 1, 2, 12)


class TestConcolic(unittest.TestCase):

    def test_run1(self):
        self.assertEqual(create_contest("A", S, E, [], NOW)[0], True)

    def test_run2(self):
        self.assertEqual(create_contest("A", S, D(2027, 1, 3, 11), [], NOW)[1], "Too long")

    def test_run3(self):
        self.assertEqual(create_contest("A", S, D(2027, 1, 2, 10, 10), [], NOW)[1], "Too short")

    def test_run4(self):
        self.assertEqual(create_contest("A", D(2026, 12, 31, 10), D(2026, 12, 31, 12), [], NOW)[1], "Start is in the past")

    def test_run5(self):
        self.assertEqual(create_contest("A", S, S, [], NOW)[1], "Start must be before end")

    def test_run6(self):
        self.assertEqual(create_contest("A", "x", E, [], NOW)[1], "Invalid time")

    def test_run7(self):
        self.assertEqual(create_contest("", S, E, [], NOW)[1], "Name is required")

    def test_run8(self):
        x = [{"name": "B", "start": D(2027, 1, 3, 10), "end": D(2027, 1, 3, 12)}]
        self.assertEqual(create_contest("A", S, E, x, NOW)[0], True)

    def test_run9(self):
        x = [{"name": "B", "start": D(2027, 1, 2, 11), "end": D(2027, 1, 2, 13)}]
        self.assertEqual(create_contest("A", S, E, x, NOW)[1], "Overlaps another contest")

    def test_run10(self):
        x = [{"name": "a", "start": D(2027, 1, 3, 10), "end": D(2027, 1, 3, 12)}]
        self.assertEqual(create_contest("A", S, E, x, NOW)[1], "Duplicate name")