import unittest
from analyze_kc_na_phu_nong_chum_residual_gate import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_no_double_claim(self):
        r=cases()[3]
        self.assertEqual(evaluate(r)["awg_l"],0)
