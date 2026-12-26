
import unittest

from mak80.verdict import judge


def res(compiled=True, runtime=1, exit_code=0, output="5"):
    return {"compiled": compiled, "runtime": runtime, "exit_code": exit_code, "output": output}


class TestVerdictConcolic(unittest.TestCase):

    def test_run1(self):
        self.assertEqual(judge(res(), "5", 2), "Accepted")

    def test_run2(self):
        self.assertEqual(judge(res(output="5\n"), "5", 2), "Presentation Error")

    def test_run3(self):
        self.assertEqual(judge(res(output="6"), "5", 2), "Wrong Answer")

    def test_run4(self):
        self.assertEqual(judge(res(exit_code=1), "5", 2), "Runtime Error")

    def test_run5(self):
        self.assertEqual(judge(res(runtime=3), "5", 2), "Time Limit Exceeded")

    def test_run6(self):
        self.assertEqual(judge(res(compiled=False), "5", 2), "Compile Error")