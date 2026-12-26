
import os
import shutil
import tempfile
import unittest

from mak80.saveandloadcontest import save_contest_state, load_contest_state

GOOD = {"name": "C", "teams": ["T1"], "problems": ["A"], "submissions": [{"id": 1}]}
BAD_STATE = (False, "Invalid state")
BAD_PATH = (False, "Invalid path")


class TestSaveLoadConcolic(unittest.TestCase):

    def setUp(self):
        self.d = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.d, ignore_errors=True)

    def p(self, name="c.json"):
        return os.path.join(self.d, name)

    def bad(self, **kw):
        return save_contest_state(dict(GOOD, **kw), self.p())

    def write(self, text):
        with open(self.p(), "w", encoding="utf-8") as h:
            h.write(text)

    def test_run1(self):
        p = self.p()
        self.assertEqual(save_contest_state(GOOD, p), (True, p))
        self.assertTrue(os.path.exists(p))

    def test_run2(self):
        self.assertEqual(save_contest_state(GOOD, self.p("c.txt")), BAD_PATH)

    def test_run3(self):
        self.assertEqual(save_contest_state(GOOD, ""), BAD_PATH)

    def test_run4(self):
        self.assertEqual(save_contest_state("x", self.p()), BAD_STATE)

    def test_run5(self):
        state = {k: v for k, v in GOOD.items() if k != "teams"}
        self.assertEqual(save_contest_state(state, self.p()), BAD_STATE)

    def test_run6(self):
        self.assertEqual(self.bad(name=""), BAD_STATE)

    def test_run7(self):
        self.assertEqual(self.bad(teams="x"), BAD_STATE)

    def test_run8(self):
        self.assertEqual(self.bad(teams=[""]), BAD_STATE)

    def test_run9(self):
        self.assertEqual(self.bad(problems="x"), BAD_STATE)

    def test_run10(self):
        self.assertEqual(self.bad(problems=[5]), BAD_STATE)

    def test_run11(self):
        self.assertEqual(self.bad(submissions="x"), BAD_STATE)

    def test_run12(self):
        self.assertEqual(self.bad(submissions=[1]), BAD_STATE)

    def test_run13(self):
        path = os.path.join(self.d, "nofolder", "c.json")
        self.assertEqual(save_contest_state(GOOD, path), (False, "Cannot write file"))

    def test_run14(self):
        self.assertEqual(self.bad(submissions=[{"a": object()}]), (False, "Cannot write file"))

    def test_run15(self):
        save_contest_state(GOOD, self.p())
        self.assertEqual(load_contest_state(self.p()), (True, GOOD))

    def test_run16(self):
        self.assertEqual(load_contest_state(self.p("c.txt")), BAD_PATH)

    def test_run17(self):
        self.assertEqual(load_contest_state(self.p("missing.json")), (False, "File not found"))

    def test_run18(self):
        self.write("not json")
        self.assertEqual(load_contest_state(self.p()), (False, "Invalid JSON"))

    def test_run19(self):
        os.mkdir(self.p("d.json"))
        self.assertEqual(load_contest_state(self.p("d.json")), (False, "Cannot read file"))

    def test_run20(self):
        self.write("[]")
        self.assertEqual(load_contest_state(self.p()), BAD_STATE)