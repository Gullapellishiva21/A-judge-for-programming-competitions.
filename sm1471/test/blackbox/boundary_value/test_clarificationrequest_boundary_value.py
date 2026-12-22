# Black-box testing, technique: boundary value analysis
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


class TestBoundaryValue(unittest.TestCase):
    def test_bv_question_length_1(self):
        result = sub(question='q' * 1)
        self.assertTrue(result[0])
        self.assertEqual(len(result[1][0]['question']), 1)

    def test_bv_question_length_499(self):
        result = sub(question='q' * 499)
        self.assertTrue(result[0])
        self.assertEqual(len(result[1][0]['question']), 499)

    def test_bv_question_length_500(self):
        result = sub(question='q' * 500)
        self.assertTrue(result[0])
        self.assertEqual(len(result[1][0]['question']), 500)

    def test_bv_question_length_501(self):
        self.assertEqual(sub(question='q' * 501), (False, 'Question too long'))

    def test_bv_question_length_1000(self):
        self.assertEqual(sub(question='q' * 1000), (False, 'Question too long'))

    def test_bv_question_length_500_padded_with_spaces(self):
        self.assertTrue(sub(question=' ' + 'q' * 500 + ' ')[0])

    def test_bv_question_length_501_padded_with_spaces(self):
        self.assertEqual(sub(question=' ' + 'q' * 501 + ' '), (False, 'Question too long'))

    def test_bv_question_one_char(self):
        self.assertEqual(ok(sub(question='x'))[0]['question'], 'x')

    def test_bv_question_only_space(self):
        self.assertEqual(sub(question=' '), (False, 'Invalid question'))

    def test_bv_max_length_constant(self):
        self.assertEqual(MAX_QUESTION_LENGTH, 500)

    def test_bv_submit_minute_minus_1(self):
        self.assertEqual(sub(minute=-1), (False, 'Invalid minute'))

    def test_bv_submit_minute_0(self):
        self.assertEqual(ok(sub(minute=0))[0]['minute'], 0)

    def test_bv_submit_minute_1(self):
        self.assertEqual(ok(sub(minute=1))[0]['minute'], 1)

    def test_bv_submit_minute_1000000(self):
        self.assertEqual(ok(sub(minute=1000000))[0]['minute'], 1000000)

    def test_bv_answer_minute_minus_1_question_at_5(self):
        self.assertEqual(ans(minute=-1), (False, 'Invalid minute'))

    def test_bv_answer_minute_0_question_at_5(self):
        self.assertEqual(ans(minute=0), (False, 'Answer before question'))

    def test_bv_answer_minute_4_question_at_5(self):
        self.assertEqual(ans(minute=4), (False, 'Answer before question'))

    def test_bv_answer_minute_5_question_at_5(self):
        self.assertEqual(ok(ans(minute=5))[0]['answer_minute'], 5)

    def test_bv_answer_minute_6_question_at_5(self):
        self.assertEqual(ok(ans(minute=6))[0]['answer_minute'], 6)

    def test_bv_answer_minute_zero_question_at_zero(self):
        self.assertEqual(ok(ans([entry(minute=0)], minute=0))[0]['answer_minute'], 0)

    def test_bv_answer_minute_one_after_question_at_zero(self):
        self.assertEqual(ok(ans([entry(minute=0)], minute=1))[0]['answer_minute'], 1)

    def test_bv_request_id_0_of_3(self):
        self.assertEqual(ans([entry(1), entry(2), entry(3)], request_id=0), (False, 'Request not found'))

    def test_bv_request_id_1_of_3(self):
        result = ok(ans([entry(1), entry(2), entry(3)], request_id=1))
        self.assertEqual(result[0]['status'], 'answered')

    def test_bv_request_id_2_of_3(self):
        result = ok(ans([entry(1), entry(2), entry(3)], request_id=2))
        self.assertEqual(result[1]['status'], 'answered')

    def test_bv_request_id_3_of_3(self):
        result = ok(ans([entry(1), entry(2), entry(3)], request_id=3))
        self.assertEqual(result[2]['status'], 'answered')

    def test_bv_request_id_4_of_3(self):
        self.assertEqual(ans([entry(1), entry(2), entry(3)], request_id=4), (False, 'Request not found'))

    def test_bv_submit_id_after_zero_entries(self):
        self.assertEqual(ok(sub([]))[0]['id'], 1)

    def test_bv_submit_id_after_one_entry(self):
        self.assertEqual(ok(sub([entry()]))[1]['id'], 2)

    def test_bv_list_status_open_boundary(self):
        self.assertEqual(list_clarifications([entry()], status='open'), (True, [entry()]))

    def test_bv_list_status_answered_boundary(self):
        self.assertEqual(list_clarifications([entry()], status='answered'), (True, []))

    def test_bv_list_single_entry_no_filter(self):
        self.assertEqual(list_clarifications([entry()]), (True, [entry()]))

    def test_bv_submit_requests_boundary_list_vs_tuple(self):
        self.assertEqual(submit_clarification((), 'r', 'A', 'q', 1), (False, 'Invalid requests'))

    def test_bv_answer_requests_boundary_list_vs_tuple(self):
        self.assertEqual(answer_clarification((), 1, 'a', 'j', 1), (False, 'Invalid requests'))

    def test_bv_list_requests_boundary_list_vs_tuple(self):
        self.assertEqual(list_clarifications(()), (False, 'Invalid requests'))

    def test_bv_submit_team_blank_boundary(self):
        self.assertEqual(sub(team=' '), (False, 'Invalid team'))

    def test_bv_submit_problem_blank_boundary(self):
        self.assertEqual(sub(problem=' '), (False, 'Invalid problem'))

    def test_bv_answer_judge_blank_boundary(self):
        self.assertEqual(ans(judge=' '), (False, 'Invalid judge'))

    def test_bv_request_id_true_boundary(self):
        self.assertEqual(ans(request_id=True), (False, 'Invalid request id'))

    def test_bv_already_answered_boundary(self):
        self.assertEqual(ans([answered(1), entry(2)], request_id=1), (False, 'Already answered'))

    def test_bv_list_status_empty_string_boundary(self):
        self.assertEqual(list_clarifications([], status=''), (False, 'Invalid status'))

    def test_bv_list_team_filter_excludes_boundary(self):
        self.assertEqual(list_clarifications([entry(team='a')], team='b'), (True, []))

    def test_bv_list_problem_filter_excludes_boundary(self):
        self.assertEqual(list_clarifications([entry(problem='A')], problem='B'), (True, []))

    def test_bv_statuses_constant(self):
        self.assertEqual(STATUSES, ('open', 'answered'))

    def test_bv_answer_of_one_character(self):
        self.assertEqual(ok(ans(answer='y'))[0]['answer'], 'y')

    def test_bv_answer_whitespace_only(self):
        self.assertEqual(ans(answer='\t'), (False, 'Invalid answer'))

    def test_bv_team_one_character(self):
        self.assertEqual(ok(sub(team='t'))[0]['team'], 't')

    def test_bv_problem_one_character(self):
        self.assertEqual(ok(sub(problem='p'))[0]['problem'], 'p')

