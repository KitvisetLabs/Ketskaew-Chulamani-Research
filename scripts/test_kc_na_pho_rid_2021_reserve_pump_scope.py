import unittest
from analyze_kc_na_pho_rid_2021_reserve_pump_scope import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_missing_not_zero(self):
        self.assertIsNone(evaluate(cases()[0])['accepted_local_delivery'])
        self.assertEqual(evaluate(cases()[2])['accepted_local_delivery'],0)

