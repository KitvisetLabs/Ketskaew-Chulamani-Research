import unittest
from analyze_kc_ban_du_dla_info_transfer_metadata_scope import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_zero_and_missing(self):
        self.assertIsNone(evaluate(cases()[0])["reported_stock"])
        self.assertEqual(evaluate(cases()[2])["reported_stock"],0)
        self.assertIsNone(evaluate(cases()[2])["actual_site_supply"])
