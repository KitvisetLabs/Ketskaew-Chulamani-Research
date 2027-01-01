import unittest
from analyze_kc_seasonal_glazing_and_peace_duration import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_cooler_not_energy_reduction(self):
        got=evaluate({"kind":"season","temp_delta":-.66,"energy_delta":7.07})
        self.assertTrue(got["cooler"])
        self.assertFalse(got["less_energy"])
        self.assertFalse(got["approved"])
    def test_no_inferred_annual(self):
        self.assertIsNone(evaluate({"kind":"annual","total_saving":7.07,"cooling_saving":15.16})["annual_from_season"])
