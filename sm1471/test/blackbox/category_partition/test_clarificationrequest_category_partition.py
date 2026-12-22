# Black-box testing, technique: category partition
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


class TestCategoryPartition(unittest.TestCase):
    def test_cp_submit_requests_0(self):
        self.assertEqual(submit_clarification(None, 'red', 'A', 'q', 1), (False, 'Invalid requests'))

    def test_cp_answer_requests_0(self):
        self.assertEqual(answer_clarification(None, 1, 'a', 'j', 1), (False, 'Invalid requests'))

    def test_cp_list_requests_0(self):
        self.assertEqual(list_clarifications(None), (False, 'Invalid requests'))

    def test_cp_submit_requests_1(self):
        self.assertEqual(submit_clarification('abc', 'red', 'A', 'q', 1), (False, 'Invalid requests'))

    def test_cp_answer_requests_1(self):
        self.assertEqual(answer_clarification('abc', 1, 'a', 'j', 1), (False, 'Invalid requests'))

    def test_cp_list_requests_1(self):
        self.assertEqual(list_clarifications('abc'), (False, 'Invalid requests'))

    def test_cp_submit_requests_2(self):
        self.assertEqual(submit_clarification({}, 'red', 'A', 'q', 1), (False, 'Invalid requests'))

    def test_cp_answer_requests_2(self):
        self.assertEqual(answer_clarification({}, 1, 'a', 'j', 1), (False, 'Invalid requests'))

    def test_cp_list_requests_2(self):
        self.assertEqual(list_clarifications({}), (False, 'Invalid requests'))

    def test_cp_submit_requests_3(self):
        self.assertEqual(submit_clarification((), 'red', 'A', 'q', 1), (False, 'Invalid requests'))

    def test_cp_answer_requests_3(self):
        self.assertEqual(answer_clarification((), 1, 'a', 'j', 1), (False, 'Invalid requests'))

    def test_cp_list_requests_3(self):
        self.assertEqual(list_clarifications(()), (False, 'Invalid requests'))

    def test_cp_submit_requests_4(self):
        self.assertEqual(submit_clarification(5, 'red', 'A', 'q', 1), (False, 'Invalid requests'))

    def test_cp_answer_requests_4(self):
        self.assertEqual(answer_clarification(5, 1, 'a', 'j', 1), (False, 'Invalid requests'))

    def test_cp_list_requests_4(self):
        self.assertEqual(list_clarifications(5), (False, 'Invalid requests'))

    def test_cp_team_none(self):
        self.assertEqual(sub(team=None), (False, 'Invalid team'))

    def test_cp_problem_none(self):
        self.assertEqual(sub(problem=None), (False, 'Invalid problem'))

    def test_cp_question_none(self):
        self.assertEqual(sub(question=None), (False, 'Invalid question'))

    def test_cp_answer_none(self):
        self.assertEqual(ans(answer=None), (False, 'Invalid answer'))

    def test_cp_judge_none(self):
        self.assertEqual(ans(judge=None), (False, 'Invalid judge'))

    def test_cp_team_empty(self):
        self.assertEqual(sub(team=''), (False, 'Invalid team'))

    def test_cp_problem_empty(self):
        self.assertEqual(sub(problem=''), (False, 'Invalid problem'))

    def test_cp_question_empty(self):
        self.assertEqual(sub(question=''), (False, 'Invalid question'))

    def test_cp_answer_empty(self):
        self.assertEqual(ans(answer=''), (False, 'Invalid answer'))

    def test_cp_judge_empty(self):
        self.assertEqual(ans(judge=''), (False, 'Invalid judge'))

    def test_cp_team_blank(self):
        self.assertEqual(sub(team='   '), (False, 'Invalid team'))

    def test_cp_problem_blank(self):
        self.assertEqual(sub(problem='   '), (False, 'Invalid problem'))

    def test_cp_question_blank(self):
        self.assertEqual(sub(question='   '), (False, 'Invalid question'))

    def test_cp_answer_blank(self):
        self.assertEqual(ans(answer='   '), (False, 'Invalid answer'))

    def test_cp_judge_blank(self):
        self.assertEqual(ans(judge='   '), (False, 'Invalid judge'))

    def test_cp_team_int(self):
        self.assertEqual(sub(team=5), (False, 'Invalid team'))

    def test_cp_problem_int(self):
        self.assertEqual(sub(problem=5), (False, 'Invalid problem'))

    def test_cp_question_int(self):
        self.assertEqual(sub(question=5), (False, 'Invalid question'))

    def test_cp_answer_int(self):
        self.assertEqual(ans(answer=5), (False, 'Invalid answer'))

    def test_cp_judge_int(self):
        self.assertEqual(ans(judge=5), (False, 'Invalid judge'))

    def test_cp_team_list(self):
        self.assertEqual(sub(team=['a']), (False, 'Invalid team'))

    def test_cp_problem_list(self):
        self.assertEqual(sub(problem=['a']), (False, 'Invalid problem'))

    def test_cp_question_list(self):
        self.assertEqual(sub(question=['a']), (False, 'Invalid question'))

    def test_cp_answer_list(self):
        self.assertEqual(ans(answer=['a']), (False, 'Invalid answer'))

    def test_cp_judge_list(self):
        self.assertEqual(ans(judge=['a']), (False, 'Invalid judge'))

    def test_cp_submit_minute_negative(self):
        self.assertEqual(sub(minute=-1), (False, 'Invalid minute'))

    def test_cp_answer_minute_negative(self):
        self.assertEqual(ans(minute=-1), (False, 'Invalid minute'))

    def test_cp_submit_minute_float(self):
        self.assertEqual(sub(minute=1.5), (False, 'Invalid minute'))

    def test_cp_answer_minute_float(self):
        self.assertEqual(ans(minute=1.5), (False, 'Invalid minute'))

    def test_cp_submit_minute_true(self):
        self.assertEqual(sub(minute=True), (False, 'Invalid minute'))

    def test_cp_answer_minute_true(self):
        self.assertEqual(ans(minute=True), (False, 'Invalid minute'))

    def test_cp_submit_minute_string(self):
        self.assertEqual(sub(minute='5'), (False, 'Invalid minute'))

    def test_cp_answer_minute_string(self):
        self.assertEqual(ans(minute='5'), (False, 'Invalid minute'))

    def test_cp_submit_minute_none(self):
        self.assertEqual(sub(minute=None), (False, 'Invalid minute'))

    def test_cp_answer_minute_none(self):
        self.assertEqual(ans(minute=None), (False, 'Invalid minute'))

    def test_cp_request_id_str(self):
        self.assertEqual(ans(request_id='1'), (False, 'Invalid request id'))

    def test_cp_request_id_float(self):
        self.assertEqual(ans(request_id=1.0), (False, 'Invalid request id'))

    def test_cp_request_id_none(self):
        self.assertEqual(ans(request_id=None), (False, 'Invalid request id'))

    def test_cp_request_id_true(self):
        self.assertEqual(ans(request_id=True), (False, 'Invalid request id'))

    def test_cp_request_id_list(self):
        self.assertEqual(ans(request_id=[1]), (False, 'Invalid request id'))

    def test_cp_question_too_long(self):
        self.assertEqual(sub(question='q' * 600), (False, 'Question too long'))

    def test_cp_valid_submit_empty_list(self):
        result = ok(sub())
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]['id'], 1)
        self.assertEqual(result[0]['status'], 'open')

    def test_cp_valid_submit_second_gets_id_2(self):
        result = ok(sub([entry()], team='blue'))
        self.assertEqual([e['id'] for e in result], [1, 2])

    def test_cp_valid_submit_fields(self):
        result = ok(sub(team='blue', problem='B', question='Why?', minute=7))
        self.assertEqual(result[0], entry(1, 'blue', 'B', 'Why?', 7))

    def test_cp_submit_strips_team(self):
        self.assertEqual(ok(sub(team='  red  '))[0]['team'], 'red')

    def test_cp_submit_strips_problem(self):
        self.assertEqual(ok(sub(problem='  A '))[0]['problem'], 'A')

    def test_cp_submit_strips_question(self):
        self.assertEqual(ok(sub(question='  hello  '))[0]['question'], 'hello')

    def test_cp_submit_does_not_change_input(self):
        original = [entry()]
        sub(original, team='blue')
        self.assertEqual(original, [entry()])

    def test_cp_submit_new_entry_unanswered(self):
        e = ok(sub())[0]
        self.assertEqual((e['answer'], e['judge'], e['answer_minute']), (None, None, None))

    def test_cp_valid_answer(self):
        result = ok(ans())
        self.assertEqual(result[0]['status'], 'answered')
        self.assertEqual(result[0]['answer'], 'Yes')
        self.assertEqual(result[0]['judge'], 'judge1')
        self.assertEqual(result[0]['answer_minute'], 9)

    def test_cp_answer_strips_text(self):
        result = ok(ans(answer='  Yes ', judge=' j '))
        self.assertEqual((result[0]['answer'], result[0]['judge']), ('Yes', 'j'))

    def test_cp_answer_missing_id(self):
        self.assertEqual(ans(request_id=99), (False, 'Request not found'))

    def test_cp_answer_zero_id(self):
        self.assertEqual(ans(request_id=0), (False, 'Request not found'))

    def test_cp_answer_negative_id(self):
        self.assertEqual(ans(request_id=-1), (False, 'Request not found'))

    def test_cp_answer_empty_list(self):
        self.assertEqual(answer_clarification([], 1, 'a', 'j', 1), (False, 'Request not found'))

    def test_cp_answer_already_answered(self):
        self.assertEqual(ans([answered()]), (False, 'Already answered'))

    def test_cp_answer_before_question(self):
        self.assertEqual(ans(minute=4), (False, 'Answer before question'))

    def test_cp_answer_only_target_changes(self):
        start = [entry(1), entry(2, 'blue')]
        result = ok(ans(start, request_id=2))
        self.assertEqual(result[0], entry(1))
        self.assertEqual(result[1]['status'], 'answered')

    def test_cp_answer_does_not_change_input(self):
        start = [entry()]
        ans(start)
        self.assertEqual(start, [entry()])

    def test_cp_list_all(self):
        data = [entry(1), answered(2)]
        self.assertEqual(list_clarifications(data), (True, data))

    def test_cp_list_empty(self):
        self.assertEqual(list_clarifications([]), (True, []))

    def test_cp_list_open(self):
        data = [entry(1), answered(2)]
        self.assertEqual(list_clarifications(data, status='open'), (True, [entry(1)]))

    def test_cp_list_answered(self):
        data = [entry(1), answered(2)]
        self.assertEqual(list_clarifications(data, status='answered'), (True, [answered(2)]))

    def test_cp_list_team(self):
        data = [entry(1, 'red'), entry(2, 'blue')]
        self.assertEqual(list_clarifications(data, team='blue'), (True, [entry(2, 'blue')]))

    def test_cp_list_problem(self):
        data = [entry(1, problem='A'), entry(2, problem='B')]
        self.assertEqual(list_clarifications(data, problem='B'), (True, [entry(2, problem='B')]))

    def test_cp_list_combined(self):
        data = [entry(1, 'red', 'A'), entry(2, 'red', 'B'), entry(3, 'blue', 'A')]
        self.assertEqual(list_clarifications(data, team='red', problem='A'), (True, [entry(1, 'red', 'A')]))

    def test_cp_list_no_match(self):
        self.assertEqual(list_clarifications([entry()], team='nobody'), (True, []))

    def test_cp_list_invalid_status_word(self):
        self.assertEqual(list_clarifications([entry()], status='closed'), (False, 'Invalid status'))

    def test_cp_list_invalid_status_uppercase(self):
        self.assertEqual(list_clarifications([entry()], status='OPEN'), (False, 'Invalid status'))

    def test_cp_list_invalid_status_number(self):
        self.assertEqual(list_clarifications([entry()], status=1), (False, 'Invalid status'))

    def test_cp_list_invalid_status_empty(self):
        self.assertEqual(list_clarifications([entry()], status=''), (False, 'Invalid status'))

    def test_cp_list_team_case_sensitive(self):
        self.assertEqual(list_clarifications([entry(team='red')], team='RED'), (True, []))

    def test_cp_list_keeps_order(self):
        data = [entry(3), entry(1), entry(2)]
        self.assertEqual([e['id'] for e in ok(list_clarifications(data))], [3, 1, 2])

