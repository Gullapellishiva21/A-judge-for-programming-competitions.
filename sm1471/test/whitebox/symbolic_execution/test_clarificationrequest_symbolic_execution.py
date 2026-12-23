# White-box testing, technique: symbolic execution and concolic testing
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


class TestSymbolicExecution(unittest.TestCase):
    def test_path_submit_s1_requests_not_list(self):
        self.assertEqual(submit_clarification(0, 'r', 'A', 'q', 1), (False, 'Invalid requests'))

    def test_path_submit_s2_team_invalid(self):
        self.assertEqual(sub(team=0), (False, 'Invalid team'))

    def test_path_submit_s3_problem_invalid(self):
        self.assertEqual(sub(problem=0), (False, 'Invalid problem'))

    def test_path_submit_s4_question_invalid(self):
        self.assertEqual(sub(question=0), (False, 'Invalid question'))

    def test_path_submit_s5_question_too_long(self):
        self.assertEqual(sub(question='q' * 501), (False, 'Question too long'))

    def test_path_submit_s6_minute_invalid(self):
        self.assertEqual(sub(minute=-5), (False, 'Invalid minute'))

    def test_path_submit_s7_success(self):
        self.assertEqual(sub([], 'a', 'B', 'why', 3), (True, [entry(1, 'a', 'B', 'why', 3)]))

    def test_path_answer_a1_requests_not_list(self):
        self.assertEqual(answer_clarification(0, 1, 'a', 'j', 1), (False, 'Invalid requests'))

    def test_path_answer_a2_id_invalid(self):
        self.assertEqual(ans(request_id=1.0), (False, 'Invalid request id'))

    def test_path_answer_a3_answer_invalid(self):
        self.assertEqual(ans(answer=0), (False, 'Invalid answer'))

    def test_path_answer_a4_judge_invalid(self):
        self.assertEqual(ans(judge=0), (False, 'Invalid judge'))

    def test_path_answer_a5_minute_invalid(self):
        self.assertEqual(ans(minute=-1), (False, 'Invalid minute'))

    def test_path_answer_a6_not_found(self):
        self.assertEqual(ans([entry(1)], request_id=2), (False, 'Request not found'))

    def test_path_answer_a7_already_answered(self):
        self.assertEqual(ans([answered(1)], request_id=1), (False, 'Already answered'))

    def test_path_answer_a8_answer_before_question(self):
        self.assertEqual(ans([entry(1, minute=10)], minute=9), (False, 'Answer before question'))

    def test_path_answer_a9_success(self):
        self.assertEqual(ans([entry(1, minute=10)], 1, 'ok', 'j', 10), (True, [answered(1, minute=10, answer='ok', judge='j', answer_minute=10)]))

    def test_path_list_l1_requests_not_list(self):
        self.assertEqual(list_clarifications(0), (False, 'Invalid requests'))

    def test_path_list_l2_status_invalid(self):
        self.assertEqual(list_clarifications([], status='z'), (False, 'Invalid status'))

    def test_path_list_l3_all_filters_off(self):
        data = [entry(1), answered(2)]
        self.assertEqual(list_clarifications(data), (True, data))

    def test_path_list_l4_status_filter(self):
        data = [entry(1), answered(2)]
        self.assertEqual(list_clarifications(data, status='answered'), (True, [answered(2)]))

    def test_path_list_l5_team_filter(self):
        data = [entry(1, 'a'), entry(2, 'b')]
        self.assertEqual(list_clarifications(data, team='a'), (True, [entry(1, 'a')]))

    def test_path_list_l6_problem_filter(self):
        data = [entry(1, problem='A'), entry(2, problem='B')]
        self.assertEqual(list_clarifications(data, problem='A'), (True, [entry(1, problem='A')]))

    def test_path_list_l7_all_filters_on(self):
        data = [entry(1, 'a', 'A'), entry(2, 'a', 'B'), answered(3, 'a', 'A')]
        self.assertEqual(list_clarifications(data, 'open', 'a', 'A'), (True, [entry(1, 'a', 'A')]))

    def test_concolic_run_1_valid_then_negate_minute(self):
        self.assertTrue(sub(minute=0)[0])
        self.assertFalse(sub(minute=-1)[0])

    def test_concolic_run_2_answer_equal_minute_then_less(self):
        self.assertTrue(ans([entry(minute=4)], minute=4)[0])
        self.assertFalse(ans([entry(minute=4)], minute=3)[0])

    def test_concolic_run_3_id_match_then_negate(self):
        self.assertTrue(ans([entry(1)], request_id=1)[0])
        self.assertFalse(ans([entry(1)], request_id=2)[0])

    def test_concolic_run_4_length_500_then_501(self):
        self.assertTrue(sub(question='q' * 500)[0])
        self.assertFalse(sub(question='q' * 501)[0])

