import unittest
from analyze_kc_ban_du_gate_independent_area_budget_scope import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_budget_not_spend(self):
        self.assertEqual(evaluate(cases()[3])["planned_repair_thb"],2000000)
        self.assertIsNone(evaluate(cases()[3])["actual_spend"])
        self.assertIsNone(evaluate(cases()[2])["current_water_stock"])
