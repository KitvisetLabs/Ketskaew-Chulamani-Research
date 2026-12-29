import unittest
from analyze_kc_ridge_dew_area_quality_boundary import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_total_unchanged(self):
        self.assertAlmostEqual(evaluate(cases()[0])["gross_l_m2"]*850,evaluate(cases()[1])["gross_l_m2"]*680)
