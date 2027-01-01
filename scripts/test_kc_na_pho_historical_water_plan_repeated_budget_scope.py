import unittest
from analyze_kc_na_pho_historical_water_plan_repeated_budget_scope import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_no_actual_spend(self):
        for r in cases():
            self.assertIsNone(evaluate(r)["actual_spend"])
            self.assertIsNone(evaluate(r)["actual_built_length"])
