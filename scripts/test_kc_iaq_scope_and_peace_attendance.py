import unittest
from analyze_kc_iaq_scope_and_peace_attendance import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_scope_not_clearance(self):
        got=evaluate({"kind":"air","monitored":10,"intervened":1,"ach":.4})
        self.assertFalse(got["clearance_verified"])
        self.assertFalse(got["approved"])
    def test_attendance_is_not_completion(self):
        got=evaluate({"kind":"peace","total":849,"invited":549,"control":300,"declined":5,"never_attended":84})
        self.assertIsNone(got["completed"])
        self.assertFalse(got["kc_efficacy"])
