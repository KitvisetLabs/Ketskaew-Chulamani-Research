import unittest
from analyze_kc_thai_awg_time_denominator_scope import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_no_duration_no_daily(self):
        self.assertIsNone(evaluate(cases()[1])["conditional_daily_ml"])
