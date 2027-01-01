import unittest
from analyze_kc_water_chain_operational_verification import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_no_potability(self):
        self.assertFalse(evaluate(cases()[-1])["potability"])
