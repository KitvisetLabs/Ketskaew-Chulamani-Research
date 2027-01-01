import unittest
from analyze_kc_ruts_monthly_area_denominators import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_missing_month_holds_share(self):
        self.assertIsNone(evaluate(cases()[1])["area_share"])
