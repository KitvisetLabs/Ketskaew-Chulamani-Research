import unittest
from analyze_kc_ban_du_erosion_model_scope import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_regional_arithmetic(self):
        area=[86120532,12096270,5640647,349607,1326905]
        self.assertEqual(sum(area),105533961)
        self.assertEqual(sum(area[2:]),7317159)

