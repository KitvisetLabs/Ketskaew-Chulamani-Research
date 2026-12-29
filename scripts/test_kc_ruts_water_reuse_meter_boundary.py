import unittest
from analyze_kc_ruts_water_reuse_meter_boundary import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_no_meter_no_claim(self):
        r=cases()[1].copy()
        r["reuse"]=1000000
        self.assertIsNone(evaluate(r)["reuse"])
