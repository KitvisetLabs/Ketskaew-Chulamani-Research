import unittest
from analyze_kc_humidity_recovery_quality_boundary import cases,evaluate
class TestFixture(unittest.TestCase):
    def test_cases(self):
        for r in cases():
            with self.subTest(case=r["id"]):
                self.assertEqual(evaluate(r),r["expect"])
    def test_unknown_acceptance(self):
        r=cases()[1].copy();r["accepted"]=None
        self.assertIsNone(evaluate(r)["qualified_kg_m2"])
