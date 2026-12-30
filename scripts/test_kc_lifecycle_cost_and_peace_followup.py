import unittest
from analyze_kc_lifecycle_cost_and_peace_followup import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_financial_and_peace_separate(self):
        self.assertIsNone(evaluate(cases()[0])["actual_cost"])
        self.assertIsNone(evaluate(cases()[0])["peace"])
