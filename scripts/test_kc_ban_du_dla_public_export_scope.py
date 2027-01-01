import unittest
from analyze_kc_ban_du_dla_public_export_scope import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_one_dated_stock(self):
        self.assertEqual(sum(evaluate(r)['dated_stock'] is not None for r in cases()),1)

