import unittest
from analyze_kc_thermal_glare_sample_and_peace_analogy import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_missing_denominator_and_peace(self):
        self.assertIsNone(evaluate(cases()[1])["class_a_pct"])
        self.assertIsNone(evaluate(cases()[0])["peace"])
