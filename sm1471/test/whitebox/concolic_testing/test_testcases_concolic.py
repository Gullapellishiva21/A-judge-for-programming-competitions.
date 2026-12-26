
import unittest

import sm1471.testcases as tc

def case(case_id, hidden=False):
    return {"id": case_id, "input": "1", "expected": "2", "hidden": hidden}


class TestTestCasesConcolic(unittest.TestCase):
    def test_run1(self):
        self.assertTrue(tc._valid_cases([]))

    def test_run2(self):
        self.assertTrue(tc._valid_cases([case(1)]))

    def test_run3(self):
        self.assertFalse(tc._valid_cases('x'))

    def test_run4(self):
        self.assertFalse(tc._valid_cases(['x']))

    def test_run5(self):
        self.assertFalse(tc._valid_cases([{'id': 1}]))

    def test_run6(self):
        self.assertFalse(tc._valid_cases([case('1')]))

    def test_run7(self):
        self.assertFalse(tc._valid_cases([case(True)]))

    def test_run8(self):
        self.assertFalse(tc._valid_cases([case(0)]))

    def test_run9(self):
        self.assertFalse(tc._valid_cases([case(1), case(1)]))

    def test_run10(self):
        self.assertFalse(tc._valid_cases([dict(case(1), input=5)]))

    def test_run11(self):
        self.assertFalse(tc._valid_cases([dict(case(1), expected=5)]))

    def test_run12(self):
        self.assertFalse(tc._valid_cases([dict(case(1), hidden='no')]))

    def test_run13(self):
        self.assertEqual(tc.add_test_case('x', '1', '2'), (False, 'Invalid cases'))

    def test_run14(self):
        self.assertEqual(tc.add_test_case([], 5, '2'), (False, 'Invalid input'))

    def test_run15(self):
        self.assertEqual(tc.add_test_case([], '1', 5), (False, 'Invalid expected output'))

    def test_run16(self):
        self.assertEqual(tc.add_test_case([], '1', '  '), (False, 'Invalid expected output'))

    def test_run17(self):
        self.assertEqual(tc.add_test_case([], '1', '2', 'x'), (False, 'Invalid hidden flag'))

    def test_run18(self):
        self.assertEqual(tc.add_test_case([], '1', '2'), (True, [case(1)]))

    def test_run19(self):
        self.assertEqual(tc.add_test_case([case(3), case(1)], '1', '2')[1][-1]['id'], 4)

    def test_run20(self):
        self.assertEqual(tc.add_test_case([], '1', '2', True)[1][0]['hidden'], True)

    def test_run21(self):
        cases = [case(1)]
        tc.add_test_case(cases, '1', '2')
        self.assertEqual(cases, [case(1)])

    def test_run22(self):
        self.assertEqual(tc.remove_test_case('x', 1), (False, 'Invalid cases'))

    def test_run23(self):
        self.assertEqual(tc.remove_test_case([case(1)], '1'), (False, 'Invalid id'))

    def test_run24(self):
        self.assertEqual(tc.remove_test_case([case(1)], True), (False, 'Invalid id'))

    def test_run25(self):
        self.assertEqual(tc.remove_test_case([case(1)], 0), (False, 'Invalid id'))

    def test_run26(self):
        self.assertEqual(tc.remove_test_case([case(1)], 2), (False, 'Test case not found'))

    def test_run27(self):
        self.assertEqual(tc.remove_test_case([case(1), case(2)], 1), (True, [case(2)]))

    def test_run28(self):
        cases = [case(1), case(2)]
        tc.remove_test_case(cases, 1)
        self.assertEqual(len(cases), 2)

    def test_run29(self):
        self.assertEqual(tc.get_test_cases('x', 'admin'), (False, 'Invalid cases'))

    def test_run30(self):
        self.assertEqual(tc.get_test_cases([case(1)], 'guest'), (False, 'Invalid role'))

    def test_run31(self):
        self.assertEqual(tc.get_test_cases([case(1), case(2, True)], 'admin'), (True, [case(1), case(2, True)]))

    def test_run32(self):
        self.assertEqual(tc.get_test_cases([case(1), case(2, True)], 'participant'), (True, [case(1)]))

    def test_run33(self):
        self.assertEqual(tc.get_test_cases([case(1, True)], 'participant'), (True, []))