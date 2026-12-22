# White-box testing, technique: condition coverage
# Tool: unittest (coverage.py for coverage). Function under test: submit_clarification, answer_clarification, list_clarifications in clarificationrequest.py
# Each test states its input and expected result; run to see the actual result.

import unittest
from sm1471.clarificationrequest import submit_clarification, answer_clarification, list_clarifications, _is_text, _is_minute, STATUSES, MAX_QUESTION_LENGTH


def entry(id=1, team="red", problem="A", question="Is input sorted?", minute=5, status="open", answer=None, judge=None, answer_minute=None):
    return {"id": id, "team": team, "problem": problem, "question": question, "minute": minute,
            "status": status, "answer": answer, "judge": judge, "answer_minute": answer_minute}


def answered(id=1, team="red", problem="A", minute=5, answer="Yes", judge="judge1", answer_minute=9):
    return entry(id, team, problem, "Is input sorted?", minute, "answered", answer, judge, answer_minute)


def sub(requests=None, team="red", problem="A", question="Is input sorted?", minute=5):
    return submit_clarification([] if requests is None else requests, team, problem, question, minute)


def ans(requests=None, request_id=1, answer="Yes", judge="judge1", minute=9):
    return answer_clarification([entry()] if requests is None else requests, request_id, answer, judge, minute)


def ok(result):
    assert result[0] is True, result
    return result[1]


class TestConditionCoverage(unittest.TestCase):
    def test_cc_is_text_isinstance_true_strip_true(self):
        self.assertTrue(_is_text('a'))

    def test_cc_is_text_isinstance_true_strip_false(self):
        self.assertFalse(_is_text('   '))

    def test_cc_is_text_isinstance_false(self):
        self.assertFalse(_is_text(5))

    def test_cc_is_minute_int_false(self):
        self.assertFalse(_is_minute('1'))

    def test_cc_is_minute_int_true_bool_true(self):
        self.assertFalse(_is_minute(True))

    def test_cc_is_minute_int_true_bool_false_ge_true(self):
        self.assertTrue(_is_minute(3))

    def test_cc_is_minute_int_true_bool_false_ge_false(self):
        self.assertFalse(_is_minute(-3))

    def test_cc_answer_id_not_int_true(self):
        self.assertEqual(ans(request_id='1')[1], 'Invalid request id')

    def test_cc_answer_id_not_int_false_bool_true(self):
        self.assertEqual(ans(request_id=True)[1], 'Invalid request id')

    def test_cc_answer_id_not_int_false_bool_false(self):
        self.assertTrue(ans(request_id=1)[0])

    def test_cc_submit_length_condition_true(self):
        self.assertEqual(sub(question='q' * 501)[1], 'Question too long')

    def test_cc_submit_length_condition_false(self):
        self.assertTrue(sub(question='q' * 500)[0])

    def test_cc_answer_status_condition_true(self):
        self.assertEqual(ans([answered()])[1], 'Already answered')

    def test_cc_answer_status_condition_false(self):
        self.assertTrue(ans([entry()])[0])

    def test_cc_answer_minute_condition_true(self):
        self.assertEqual(ans(minute=2)[1], 'Answer before question')

    def test_cc_answer_minute_condition_false(self):
        self.assertTrue(ans(minute=5)[0])

    def test_cc_answer_id_equal_condition_true(self):
        self.assertEqual(ok(ans([entry(1)], request_id=1))[0]['status'], 'answered')

    def test_cc_answer_id_equal_condition_false(self):
        self.assertEqual(ok(ans([entry(1), entry(2)], request_id=2))[0]['status'], 'open')

    def test_cc_list_status_not_none_true_mismatch_true(self):
        self.assertEqual(ok(list_clarifications([entry()], status='answered')), [])

    def test_cc_list_status_not_none_true_mismatch_false(self):
        self.assertEqual(len(ok(list_clarifications([entry()], status='open'))), 1)

    def test_cc_list_status_not_none_false(self):
        self.assertEqual(len(ok(list_clarifications([entry()], status=None))), 1)

    def test_cc_list_team_not_none_true_mismatch_true(self):
        self.assertEqual(ok(list_clarifications([entry()], team='blue')), [])

    def test_cc_list_team_not_none_true_mismatch_false(self):
        self.assertEqual(len(ok(list_clarifications([entry()], team='red'))), 1)

    def test_cc_list_team_not_none_false(self):
        self.assertEqual(len(ok(list_clarifications([entry()], team=None))), 1)

    def test_cc_list_problem_not_none_true_mismatch_true(self):
        self.assertEqual(ok(list_clarifications([entry()], problem='Z')), [])

    def test_cc_list_problem_not_none_true_mismatch_false(self):
        self.assertEqual(len(ok(list_clarifications([entry()], problem='A'))), 1)

    def test_cc_list_problem_not_none_false(self):
        self.assertEqual(len(ok(list_clarifications([entry()], problem=None))), 1)

    def test_cc_list_status_in_statuses_false(self):
        self.assertEqual(list_clarifications([], status='x')[1], 'Invalid status')

    def test_cc_list_status_in_statuses_true(self):
        self.assertTrue(list_clarifications([], status='answered')[0])

    def test_cc_requests_isinstance_list_false(self):
        self.assertFalse(submit_clarification(None, 'r', 'A', 'q', 1)[0])

    def test_cc_submit_team_invalid_branch(self):
        self.assertEqual(sub(team=None), (False, 'Invalid team'))

    def test_cc_submit_problem_invalid_branch(self):
        self.assertEqual(sub(problem=None), (False, 'Invalid problem'))

    def test_cc_submit_question_invalid_branch(self):
        self.assertEqual(sub(question=None), (False, 'Invalid question'))

    def test_cc_submit_minute_invalid_branch(self):
        self.assertEqual(sub(minute=None), (False, 'Invalid minute'))

    def test_cc_submit_requests_invalid_branch(self):
        self.assertEqual(submit_clarification(None, 'r', 'A', 'q', 1), (False, 'Invalid requests'))

    def test_cc_answer_answer_invalid_branch(self):
        self.assertEqual(ans(answer=None), (False, 'Invalid answer'))

    def test_cc_answer_judge_invalid_branch(self):
        self.assertEqual(ans(judge=None), (False, 'Invalid judge'))

    def test_cc_answer_minute_invalid_branch(self):
        self.assertEqual(ans(minute=None), (False, 'Invalid minute'))

    def test_cc_answer_not_found_branch(self):
        self.assertEqual(ans([entry(1)], request_id=7), (False, 'Request not found'))

    def test_cc_answer_requests_invalid_branch(self):
        self.assertEqual(answer_clarification(None, 1, 'a', 'j', 1), (False, 'Invalid requests'))

    def test_cc_list_requests_invalid_branch(self):
        self.assertEqual(list_clarifications(None), (False, 'Invalid requests'))

    def test_cc_requests_isinstance_list_true(self):
        self.assertTrue(sub([])[0])

