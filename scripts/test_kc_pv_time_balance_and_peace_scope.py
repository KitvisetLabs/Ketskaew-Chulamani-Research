import unittest
from analyze_kc_pv_time_balance_and_peace_scope import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_annual_positive_not_hourly_coverage(self):
        got=evaluate({"kind":"time","annual_generation":214.51,"annual_load":188.54,"bin_net":-9.2})
        self.assertTrue(got["annual_positive"])
        self.assertTrue(got["bin_deficit"])
        self.assertIsNone(got["storage_size"])
        self.assertFalse(got["approved"])
