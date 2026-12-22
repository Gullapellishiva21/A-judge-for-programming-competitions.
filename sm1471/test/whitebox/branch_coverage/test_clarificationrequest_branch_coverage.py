# White-box testing, technique: branch coverage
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


class TestBranchCoverage(unittest.TestCase):
    def test_bc_submit_requests_not_list(self):
        self.assertFalse(submit_clarification({}, 'r', 'A', 'q', 1)[0])

    def test_bc_submit_requests_list(self):
        self.assertTrue(sub([])[0])

    def test_bc_submit_team_invalid(self):
        self.assertEqual(sub(team=None)[1], 'Invalid team')

    def test_bc_submit_team_valid(self):
        self.assertTrue(sub(team='r')[0])

    def test_bc_submit_problem_invalid(self):
        self.assertEqual(sub(problem=None)[1], 'Invalid problem')

    def test_bc_submit_problem_valid(self):
        self.assertTrue(sub(problem='p')[0])

    def test_bc_submit_question_invalid(self):
        self.assertEqual(sub(question=None)[1], 'Invalid question')

    def test_bc_submit_question_valid(self):
        self.assertTrue(sub(question='q')[0])

    def test_bc_submit_question_too_long(self):
        self.assertEqual(sub(question='q' * 501)[1], 'Question too long')

    def test_bc_submit_question_not_too_long(self):
        self.assertTrue(sub(question='q' * 500)[0])

    def test_bc_submit_minute_invalid(self):
        self.assertEqual(sub(minute='1')[1], 'Invalid minute')

    def test_bc_submit_minute_valid(self):
        self.assertTrue(sub(minute=1)[0])

    def test_bc_answer_requests_not_list(self):
        self.assertFalse(answer_clarification(None, 1, 'a', 'j', 1)[0])

    def test_bc_answer_requests_list(self):
        self.assertTrue(ans()[0])

    def test_bc_answer_id_invalid(self):
        self.assertEqual(ans(request_id=None)[1], 'Invalid request id')

    def test_bc_answer_id_valid(self):
        self.assertTrue(ans(request_id=1)[0])

    def test_bc_answer_text_invalid(self):
        self.assertEqual(ans(answer=None)[1], 'Invalid answer')

    def test_bc_answer_text_valid(self):
        self.assertTrue(ans(answer='a')[0])

    def test_bc_answer_judge_invalid(self):
        self.assertEqual(ans(judge=None)[1], 'Invalid judge')

    def test_bc_answer_judge_valid(self):
        self.assertTrue(ans(judge='j')[0])

    def test_bc_answer_minute_invalid(self):
        self.assertEqual(ans(minute=None)[1], 'Invalid minute')

    def test_bc_answer_minute_valid(self):
        self.assertTrue(ans(minute=9)[0])

    def test_bc_answer_loop_id_differs(self):
        self.assertEqual(ok(ans([entry(1), entry(2)], request_id=2))[0]['status'], 'open')

    def test_bc_answer_loop_id_matches(self):
        self.assertEqual(ok(ans([entry(1), entry(2)], request_id=1))[0]['status'], 'answered')

    def test_bc_answer_status_answered(self):
        self.assertEqual(ans([answered()])[1], 'Already answered')

    def test_bc_answer_status_open(self):
        self.assertTrue(ans([entry()])[0])

    def test_bc_answer_minute_before(self):
        self.assertEqual(ans(minute=0)[1], 'Answer before question')

    def test_bc_answer_minute_not_before(self):
        self.assertTrue(ans(minute=5)[0])

    def test_bc_answer_found_false(self):
        self.assertEqual(ans([entry(1)], request_id=2)[1], 'Request not found')

    def test_bc_answer_found_true(self):
        self.assertTrue(ans([entry(1)], request_id=1)[0])

    def test_bc_list_requests_not_list(self):
        self.assertFalse(list_clarifications('x')[0])

    def test_bc_list_requests_list(self):
        self.assertTrue(list_clarifications([])[0])

    def test_bc_list_status_invalid(self):
        self.assertEqual(list_clarifications([], status='bad')[1], 'Invalid status')

    def test_bc_list_status_none(self):
        self.assertTrue(list_clarifications([], status=None)[0])

    def test_bc_list_status_valid(self):
        self.assertTrue(list_clarifications([], status='open')[0])

    def test_bc_list_status_mismatch_skipped(self):
        self.assertEqual(ok(list_clarifications([entry()], status='answered')), [])

    def test_bc_list_status_match_kept(self):
        self.assertEqual(len(ok(list_clarifications([entry()], status='open'))), 1)

    def test_bc_list_team_mismatch_skipped(self):
        self.assertEqual(ok(list_clarifications([entry()], team='x')), [])

    def test_bc_list_team_match_kept(self):
        self.assertEqual(len(ok(list_clarifications([entry()], team='red'))), 1)

    def test_bc_list_problem_mismatch_skipped(self):
        self.assertEqual(ok(list_clarifications([entry()], problem='x')), [])

    def test_bc_list_problem_match_kept(self):
        self.assertEqual(len(ok(list_clarifications([entry()], problem='A'))), 1)

    def test_bc_is_text_both_outcomes(self):
        self.assertEqual((_is_text('a'), _is_text('')), (True, False))

    def test_bc_is_minute_both_outcomes(self):
        self.assertEqual((_is_minute(1), _is_minute(-1)), (True, False))

    def test_bc_for_loop_zero_iterations(self):
        self.assertEqual(ok(list_clarifications([])), [])

    def test_bc_for_loop_many_iterations(self):
        self.assertEqual(len(ok(list_clarifications([entry(1), entry(2), entry(3)]))), 3)

