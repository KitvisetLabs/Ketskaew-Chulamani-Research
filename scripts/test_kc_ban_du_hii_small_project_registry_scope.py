import unittest
from analyze_kc_ban_du_hii_small_project_registry_scope import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_partial_not_total(self):
        r=evaluate(cases()[1])
        self.assertEqual(r["missing_capacity_rows"],2)
        self.assertIsNone(r["current_stock"])
        self.assertIsNone(r["actual_assets"])
