# White-box testing, technique: statement coverage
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


class TestStatementCoverage(unittest.TestCase):
    def test_sc_submit_invalid_requests(self):
        self.assertEqual(submit_clarification(None, 'r', 'A', 'q', 1), (False, 'Invalid requests'))

    def test_sc_submit_invalid_team(self):
        self.assertEqual(sub(team=''), (False, 'Invalid team'))

    def test_sc_submit_invalid_problem(self):
        self.assertEqual(sub(problem=''), (False, 'Invalid problem'))

    def test_sc_submit_invalid_question(self):
        self.assertEqual(sub(question=''), (False, 'Invalid question'))

    def test_sc_submit_question_too_long(self):
        self.assertEqual(sub(question='q' * 501), (False, 'Question too long'))

    def test_sc_submit_invalid_minute(self):
        self.assertEqual(sub(minute=-1), (False, 'Invalid minute'))

    def test_sc_submit_success(self):
        self.assertEqual(sub(), (True, [entry(1, minute=5)]))

    def test_sc_answer_invalid_requests(self):
        self.assertEqual(answer_clarification('x', 1, 'a', 'j', 1), (False, 'Invalid requests'))

    def test_sc_answer_invalid_id(self):
        self.assertEqual(ans(request_id='1'), (False, 'Invalid request id'))

    def test_sc_answer_invalid_answer(self):
        self.assertEqual(ans(answer=''), (False, 'Invalid answer'))

    def test_sc_answer_invalid_judge(self):
        self.assertEqual(ans(judge=''), (False, 'Invalid judge'))

    def test_sc_answer_invalid_minute(self):
        self.assertEqual(ans(minute=-1), (False, 'Invalid minute'))

    def test_sc_answer_skips_other_entries(self):
        result = ok(ans([entry(1), entry(2)], request_id=2))
        self.assertEqual(result[0], entry(1))

    def test_sc_answer_already_answered(self):
        self.assertEqual(ans([answered()]), (False, 'Already answered'))

    def test_sc_answer_before_question(self):
        self.assertEqual(ans(minute=1), (False, 'Answer before question'))

    def test_sc_answer_success(self):
        self.assertEqual(ok(ans())[0], answered(answer_minute=9))

    def test_sc_answer_not_found(self):
        self.assertEqual(ans(request_id=5), (False, 'Request not found'))

    def test_sc_list_invalid_requests(self):
        self.assertEqual(list_clarifications(None), (False, 'Invalid requests'))

    def test_sc_list_invalid_status(self):
        self.assertEqual(list_clarifications([], status='x'), (False, 'Invalid status'))

    def test_sc_list_status_filter_skips(self):
        self.assertEqual(list_clarifications([entry()], status='answered'), (True, []))

    def test_sc_list_team_filter_skips(self):
        self.assertEqual(list_clarifications([entry()], team='blue'), (True, []))

    def test_sc_list_problem_filter_skips(self):
        self.assertEqual(list_clarifications([entry()], problem='Z'), (True, []))

    def test_sc_list_returns_matches(self):
        self.assertEqual(list_clarifications([entry()], status='open', team='red', problem='A'), (True, [entry()]))

    def test_sc_is_text_true(self):
        self.assertTrue(_is_text('a'))

    def test_sc_is_text_false(self):
        self.assertFalse(_is_text(' '))

    def test_sc_is_minute_true(self):
        self.assertTrue(_is_minute(0))

    def test_sc_is_minute_false(self):
        self.assertFalse(_is_minute(-1))

