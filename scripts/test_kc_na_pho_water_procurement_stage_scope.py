import unittest
from analyze_kc_na_pho_water_procurement_stage_scope import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_unknown_not_zero(self):
        for r in cases():
            self.assertIsNone(evaluate(r)["verified_commissioned"])
            self.assertIsNone(evaluate(r)["actual_site_supply"])
