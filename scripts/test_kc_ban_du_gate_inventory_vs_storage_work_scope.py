import unittest
from analyze_kc_ban_du_gate_inventory_vs_storage_work_scope import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_dash_not_zero(self):
        self.assertIsNone(evaluate(cases()[0])["nominal_capacity_million_m3"])
        for row in cases():
            self.assertIsNone(evaluate(row)["linked_asset_id"])
            self.assertIsNone(evaluate(row)["current_storage"])
