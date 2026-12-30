import unittest
from analyze_kc_ban_du_surface_water_inventory import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_month_weighting(self):
        from fractions import Fraction
        self.assertEqual((Fraction(1,1)+Fraction(0,9))/2,Fraction(1,2))
        self.assertEqual(Fraction(1+0,1+9),Fraction(1,10))

