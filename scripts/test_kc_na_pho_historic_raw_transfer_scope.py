import unittest
from analyze_kc_na_pho_historic_raw_transfer_scope import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_report_not_capacity(self):
        for r in cases():
            self.assertIsNone(evaluate(r)["commissioned_capacity"])
            self.assertIsNone(evaluate(r)["owner_site_available"])
