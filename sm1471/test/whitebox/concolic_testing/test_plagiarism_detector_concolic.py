
import unittest

from sm1471.plagiarism_detector import PlagiarismDetector


class TestPlagiarismDetectorConcolic(unittest.TestCase):
    def setUp(self):
        self.detector = PlagiarismDetector()

    def test_run1(self):
        self.assertEqual(self.detector.normalize_code("Def Add(a, b):  # sum\n    return a+b"), "defadd(a,b):returna+b")

    def test_run2(self):
        self.assertEqual(self.detector.normalize_code(""), "")

    def test_run3(self):
        self.assertEqual(self.detector.normalize_code("# hello"), "")

    def test_run4(self):
        self.assertEqual(self.detector.normalize_code("ABC def"), "abcdef")

    def test_run5(self):
        self.assertEqual(self.detector.calculate_similarity("x = 1", "x = 1"), 100.0)

    def test_run6(self):
        self.assertEqual(self.detector.calculate_similarity("x = 1", ""), 0.0)

    def test_run7(self):
        self.assertEqual(self.detector.calculate_similarity("", "x = 1"), 0.0)

    def test_run8(self):
        self.assertEqual(self.detector.calculate_similarity("", "  # c"), 100.0)

    def test_run9(self):
        self.assertEqual(self.detector.calculate_similarity("abcde", "abcdx"), 80.0)

    def test_run10(self):
        self.assertEqual(self.detector.calculate_similarity("ab", "cd"), 0.0)

    def test_run11(self):
        self.assertEqual(self.detector.calculate_similarity("abcdefghi", "abcdefgxy"), 77.78)

    def test_run12(self):
        self.assertEqual(self.detector.calculate_similarity("A B", "ab"), 100.0)

    def test_run13(self):
        result = self.detector.check_plagiarism("x = 1", {"u1": "x = 1"})
        self.assertEqual(result, [{"user_id": "u1", "similarity": 100.0, "plagiarism_detected": True}])

    def test_run14(self):
        result = self.detector.check_plagiarism("cd", {"u1": "ab"})
        self.assertEqual(result, [{"user_id": "u1", "similarity": 0.0, "plagiarism_detected": False}])

    def test_run15(self):
        self.assertEqual(self.detector.check_plagiarism("x = 1", {}), [])

    def test_run16(self):
        result = self.detector.check_plagiarism("x = 1", {"u1": "x = 1", "u2": "ab"})
        self.assertEqual([item["user_id"] for item in result], ["u1", "u2"])
        self.assertEqual([item["plagiarism_detected"] for item in result], [True, False])

    def test_run17(self):
        result = self.detector.check_plagiarism("abcde", {"u1": "abcdx"})
        self.assertEqual((result[0]["similarity"], result[0]["plagiarism_detected"]), (80.0, True))

    def test_run18(self):
        result = self.detector.check_plagiarism("abcdefghi", {"u1": "abcdefgxy"})
        self.assertEqual((result[0]["similarity"], result[0]["plagiarism_detected"]), (77.78, False))