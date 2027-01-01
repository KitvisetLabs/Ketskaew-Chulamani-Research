import unittest
from analyze_kc_film_finite_room_inventory_scope import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_no_unlimited_supply(self):
        self.assertEqual(evaluate(cases()[0])["conditional_next_stock_g"],0.63)
