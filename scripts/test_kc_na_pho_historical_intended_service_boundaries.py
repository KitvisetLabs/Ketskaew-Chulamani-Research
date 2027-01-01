import unittest
from analyze_kc_na_pho_historical_intended_service_boundaries import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_missing_scopes(self):
        row=evaluate(cases()[0])
        self.assertEqual(row["missing_length_scopes"],2)
        self.assertIsNone(row["site_water"])
