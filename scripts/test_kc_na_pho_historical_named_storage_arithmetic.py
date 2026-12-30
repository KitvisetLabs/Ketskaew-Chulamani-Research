import unittest
from analyze_kc_na_pho_historical_named_storage_arithmetic import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_missing_is_not_actual_zero(self):
        for r in cases():
            self.assertIsNone(evaluate(r)["actual_storage"])
            self.assertIsNone(evaluate(r)["available_site_supply"])
