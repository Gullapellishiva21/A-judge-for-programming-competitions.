
import unittest

import sm1471.clarificationrequest as cl


def entry(entry_id, status, minute, team="T1", problem="A"):
    return {"id": entry_id, "team": team, "problem": problem, "question": "Q", "minute": minute,
            "status": status, "answer": None, "judge": None, "answer_minute": None}


class TestClarificationRequestConcolic(unittest.TestCase):
    def test_run1(self):
        self.assertTrue(cl._is_text('a'))

    def test_run2(self):
        self.assertFalse(cl._is_text(5))

    def test_run3(self):
        self.assertFalse(cl._is_text('  '))

    def test_run4(self):
        self.assertTrue(cl._is_minute(0))

    def test_run5(self):
        self.assertFalse(cl._is_minute(1.5))

    def test_run6(self):
        self.assertFalse(cl._is_minute(True))

    def test_run7(self):
        self.assertFalse(cl._is_minute(-1))

    def test_run8(self):
        self.assertEqual(cl.submit_clarification('x', 'T1', 'A', 'Q', 1), (False, 'Invalid requests'))

    def test_run9(self):
        self.assertEqual(cl.submit_clarification([], '', 'A', 'Q', 1), (False, 'Invalid team'))

    def test_run10(self):
        self.assertEqual(cl.submit_clarification([], 'T1', 5, 'Q', 1), (False, 'Invalid problem'))

    def test_run11(self):
        self.assertEqual(cl.submit_clarification([], 'T1', 'A', ' ', 1), (False, 'Invalid question'))

    def test_run12(self):
        self.assertEqual(cl.submit_clarification([], 'T1', 'A', 'q' * 501, 1), (False, 'Question too long'))

    def test_run13(self):
        self.assertEqual(cl.submit_clarification([], 'T1', 'A', 'Q', -1), (False, 'Invalid minute'))

    def test_run14(self):
        self.assertTrue(cl.submit_clarification([], 'T1', 'A', 'q' * 500, 0)[0])

    def test_run15(self):
        self.assertEqual(cl.submit_clarification([], ' T1 ', ' A ', ' Q ', 5), (True, [{'id': 1, 'team': 'T1', 'problem': 'A', 'question': 'Q', 'minute': 5, 'status': 'open', 'answer': None, 'judge': None, 'answer_minute': None}]))

    def test_run16(self):
        self.assertEqual(cl.submit_clarification([entry(1, 'open', 1)], 'T1', 'A', 'Q', 5)[1][1]['id'], 2)

    def test_run17(self):
        self.assertEqual(cl.answer_clarification('x', 1, 'a', 'j', 5), (False, 'Invalid requests'))

    def test_run18(self):
        self.assertEqual(cl.answer_clarification([], 'x', 'a', 'j', 5), (False, 'Invalid request id'))

    def test_run19(self):
        self.assertEqual(cl.answer_clarification([], True, 'a', 'j', 5), (False, 'Invalid request id'))

    def test_run20(self):
        self.assertEqual(cl.answer_clarification([], 1, ' ', 'j', 5), (False, 'Invalid answer'))

    def test_run21(self):
        self.assertEqual(cl.answer_clarification([], 1, 'a', 5, 5), (False, 'Invalid judge'))

    def test_run22(self):
        self.assertEqual(cl.answer_clarification([], 1, 'a', 'j', -1), (False, 'Invalid minute'))

    def test_run23(self):
        self.assertEqual(cl.answer_clarification([], 1, 'a', 'j', 5), (False, 'Request not found'))

    def test_run24(self):
        self.assertEqual(cl.answer_clarification([entry(2, 'open', 1)], 1, 'a', 'j', 5), (False, 'Request not found'))

    def test_run25(self):
        self.assertEqual(cl.answer_clarification([entry(1, 'answered', 1)], 1, 'a', 'j', 5), (False, 'Already answered'))

    def test_run26(self):
        self.assertEqual(cl.answer_clarification([entry(1, 'open', 10)], 1, 'a', 'j', 5), (False, 'Answer before question'))

    def test_run27(self):
        self.assertEqual(cl.answer_clarification([entry(1, 'open', 5)], 1, ' ok ', ' J ', 5)[1][0]['status'], 'answered')

    def test_run28(self):
        self.assertEqual(cl.answer_clarification([entry(1, 'open', 5)], 1, ' ok ', ' J ', 5)[1][0]['answer'], 'ok')

    def test_run29(self):
        self.assertEqual(cl.answer_clarification([entry(1, 'open', 5)], 1, ' ok ', ' J ', 7)[1][0]['judge'], 'J')

    def test_run30(self):
        self.assertEqual(cl.answer_clarification([entry(1, 'open', 5)], 1, 'ok', 'J', 7)[1][0]['answer_minute'], 7)

    def test_run31(self):
        self.assertEqual(cl.answer_clarification([entry(1, 'open', 5), entry(2, 'open', 5)], 2, 'ok', 'J', 7)[1][0]['status'], 'open')

    def test_run32(self):
        self.assertEqual(cl.list_clarifications('x'), (False, 'Invalid requests'))

    def test_run33(self):
        self.assertEqual(cl.list_clarifications([], status='done'), (False, 'Invalid status'))

    def test_run34(self):
        self.assertEqual(cl.list_clarifications([]), (True, []))

    def test_run35(self):
        self.assertEqual(cl.list_clarifications([entry(1, 'open', 1), entry(2, 'answered', 1)])[1], [entry(1, 'open', 1), entry(2, 'answered', 1)])

    def test_run36(self):
        self.assertEqual(cl.list_clarifications([entry(1, 'open', 1), entry(2, 'answered', 1)], status='open')[1], [entry(1, 'open', 1)])

    def test_run37(self):
        self.assertEqual(cl.list_clarifications([entry(1, 'open', 1), entry(2, 'answered', 1)], status='answered')[1], [entry(2, 'answered', 1)])

    def test_run38(self):
        self.assertEqual(cl.list_clarifications([entry(1, 'open', 1, 'T1'), entry(2, 'open', 1, 'T2')], team='T2')[1], [entry(2, 'open', 1, 'T2')])

    def test_run39(self):
        self.assertEqual(cl.list_clarifications([entry(1, 'open', 1, 'T1', 'A'), entry(2, 'open', 1, 'T1', 'B')], problem='B')[1], [entry(2, 'open', 1, 'T1', 'B')])

    def test_run40(self):
        self.assertEqual(cl.list_clarifications([entry(1, 'open', 1, 'T1', 'A'), entry(2, 'answered', 1, 'T1', 'A'), entry(3, 'open', 1, 'T2', 'A')], status='open', team='T1', problem='A')[1], [entry(1, 'open', 1, 'T1', 'A')])